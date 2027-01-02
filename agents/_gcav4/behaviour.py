"""Visual feedback and action scoring for persistent V8 instructions."""
from collections import deque
from dataclasses import dataclass, replace
from math import dist, exp, floor, hypot, isfinite
from statistics import median
import time

import cv2
import networkx as nx
import numpy as np

from .cpu import select_scored_action as combine_scores

from .perception import COLOURS, DESCRIPTOR_CONFIDENCE_MIN, Detector, Object

DIRECTION = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}
CARDINAL = dict(zip(("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"), DIRECTION))
CARDINAL.update(zip(("a", "d", "w", "s"), DIRECTION))
BLOCKED_EDGE_TTL_S = 4.0
PREDICTION_DISPATCH_ALLOWANCE_S = .05
TARGET_RESELECTION_FAILURES = 6
NAVIGATION_RECOVERY_FAILURES = 2
CAMERA_MOTION_PIXEL_DELTA = 12.0
CAMERA_MOTION_CHANGED_FRACTION = .12


def _descriptor(row):
    return (row["colour"], row["shape"], row["size"]) if row else None


def _component_id(obj):
    return int(obj.component_id if obj.component_id is not None else obj.id)


def _target_identity(kind, descriptor, obj):
    return kind, obj.semantic_class_id or tuple(descriptor), _component_id(obj)


def _canonical_indicator_identifier(name):
    return str(name or "").strip().casefold()


def _target_resource_names(descriptor, associations=(), *, class_id=None):
    """Return indicator names explicitly associated with a target descriptor."""
    target = {key: value for key, value in zip(("colour", "shape", "size"), descriptor or ())}
    return {str(row.get("resource_indicator", "")).strip().casefold()
             for row in associations if isinstance(row, dict) and
             (row["class_id"] == class_id if row.get("class_id") else
              all(row.get("target", {}).get(key) == value for key, value in target.items()))}


def _target_resource_increased(descriptor, resource_changes, associations=(), *, class_id=None):
    """Match positive measurement deltas to an LLM-associated target descriptor."""
    names = _target_resource_names(descriptor, associations, class_id=class_id)
    for name, value in resource_changes.items():
        if (str(name).strip().casefold() in names and isinstance(value, (int, float))
                and not isinstance(value, bool) and value > 0):
            return True
    return False


def _target_outcome_names(behaviour, descriptor, associations=(), *, class_id=None):
    target = {key: value for key, value in zip(("colour", "shape", "size"), descriptor or ())}
    return {str(name).strip().casefold() for row in associations
        if isinstance(row, dict) and row.get("behaviour") == behaviour and
        (row.get("class_id") == class_id if class_id else
            not row.get("class_id") and row.get("target") == target)
        for name in row.get("indicators", ())}


def _target_outcome_directions(behaviour, descriptor, associations=(), *, class_id=None):
    target = {key: value for key, value in zip(("colour", "shape", "size"), descriptor or ())}
    return {str(name).strip().casefold(): row.get("expected_change", "any")
        for row in associations if isinstance(row, dict) and
        row.get("behaviour") == behaviour and row.get("target") == target
        for name in row.get("indicators", ())}


def _movement_alignment(displacement, expected, confidence):
    """Accept movement only with reliable localization and directional evidence."""
    magnitude = hypot(*displacement) if displacement is not None else 0.0
    expected_magnitude = hypot(*expected) if expected is not None else 0.0
    if magnitude < 2 or expected_magnitude <= 1e-9 or confidence < DESCRIPTOR_CONFIDENCE_MIN:
        return False
    alignment = sum(a * b for a, b in zip(displacement, expected)) / (
        magnitude * expected_magnitude)
    return alignment >= .65


@dataclass
class Movement:
    keys: tuple
    origin: tuple
    started: float
    targets: tuple
    confidence: float
    last_point: tuple
    stable: int = 0
    moved: bool = False
    validated_displacement: tuple | None = None
    confirmed_at: float | None = None
    strategies: tuple = ()
    action_id: str | None = None
    frontier_probe: tuple | None = None
    requested_duration_s: float = .2
    player_component_id: int | None = None
    stable_scene_at_dispatch: bool = False
    unexpected_movement: bool = False


class BehaviourController:
    def __init__(self, *, advanced_prediction=True, graph_recovery_enabled=True):
        self.advanced_prediction = advanced_prediction
        self.graph_recovery_enabled = graph_recovery_enabled
        self.navigation_graph_active = False
        self.stage_verification_window_s = 130.0
        self.detector = Detector()
        self.candidate_frame = None
        self._current_perception_context = None
        self.strategy = None
        self.player = None
        self._visible = []
        self._visible_objects_by_identity = {}
        self._visible_objects_by_descriptor = {}
        self.cursor = None
        self.pending = None
        self.effects = {}
        self.reliability = {}
        self.blocked = {}
        self.movement_transitions = deque(maxlen=128)
        self.oscillating_edges = {}
        self.navigation_graph = nx.DiGraph()
        self.direction_states = {}
        self.navigation_cell_size = None
        self.navigation_positions = deque(maxlen=256)
        self.blocked_transition_history = deque(maxlen=128)
        self.frontier_visits = {}
        self.navigation_plan = {"mode": "reactive", "keys": None, "route": ()}
        self.movement_lengths = deque(maxlen=21)
        self.target_failures = {}
        self.target_failure_positions = {}
        self.action_targets = {}
        self.pending_achievement_confirmations = {}
        self.measurement_confirmed_actions = set()
        self.measurement_failed_targets = set()
        self.resource_measurement_values = {}
        self.resource_depletion_samples = {}
        self.resource_depletion_processed_requests = set()
        self.evidence = deque(maxlen=128)
        self.evidence_sequence = 0
        self.observation_id = None
        self.track_id = None
        self.track_component_id = None
        self.track_votes = {}
        self.action_intervals = {}
        self.perception_counts = {}
        self.environment_regions = ()
        self.last_descriptor_action_alignment = 0.0
        self.last_descriptor_continuity_confirmed = False
        self.motion_votes = {}
        self.motion_id = None
        self._last_motion_vote_observation_token = None
        self._last_player_vote_observation_token = None
        self.motion_discovery_stage = 1
        self.motion_stage_failure_count = 0
        self._last_motion_stage_failure_token = None
        self._motion_discovery_descriptor = None
        self._motion_result_observation_token = None
        self._motion_result_observation_value = None
        self.player_hypotheses = {}
        self.motion_baseline_observed = False
        self.localization_source = None
        self.last_localization_diagnostics = None
        self._motion_preprocess_context = None
        self._predicted_target_cache = {}
        self._spatial_pair_cache = {}
        self._relative_position_cache = {}
        self._localization_diagnostics_enabled = False
        self._localization_candidate_details = {}
        self._localization_rejection_reason = None
        self._selected_localization_source = None
        self.tracking_identity_reset_reason = None
        self.last_step = None
        self.viewport = (1, 1)
        self.now = 0.0
        self.action_duration_estimate = .15
        self.last_player_point = None
        self.tracking_confidence = 1.0
        self.inconsistent_actions = 0
        self.reacquisition_pending = False
        self.selected_target = None
        self.selected_target_resource_urgent = False
        self.selected_target_point = None
        self.selected_target_size = 0.0
        self.target_misses = {}
        self.resolved_targets = set()
        self.resolved_target_points = {}
        self.target_progress = {}
        self.previous_gray = None
        self.environment_displacement = None
        self.environment_motion_confidence = 0.0
        self.movement_dynamics = {}
        self.motion_state = {"velocity": (0.0, 0.0), "heading_rad": None}
        self.last_action_outcome = None
        self.last_action_outcome_action_id = None
        self.action_outcomes = {}
        self.action_target_outcomes = {}
        self.last_stage_action_id = None
        self.last_evaluated_targets = ()
        self.latest_indicator_changes = {}
        self.latest_indicator_progress_evidence = {}
        self.behaviour_sequence_state = []
        self.behaviour_sequence_index = 0
        self.behaviour_sequence_attempts = {}
        self.unlocalized_action_ids = set()
        self.bootstrap_movement_bindings = {}

    @property
    def visible(self):
        return self._visible

    @property
    def motion_detector(self):
        """Compatibility view of the shared detector used for all components."""
        return self.detector

    @motion_detector.setter
    def motion_detector(self, detector):
        self.detector = detector

    @visible.setter
    def visible(self, groups):
        """Keep exact behaviour/descriptor/track lookups aligned with visible groups."""
        self._visible = list(groups)
        self._visible_objects_by_identity = {}
        self._visible_objects_by_descriptor = {}
        for kind, descriptor, objects, _priority in self._visible:
            self._visible_objects_by_descriptor.setdefault(descriptor, []).extend(objects)
            for obj in objects:
                self._visible_objects_by_identity.setdefault(
                    _target_identity(kind, descriptor, obj), obj)
        self._predicted_target_cache.clear()
        self._spatial_pair_cache.clear()
        self._relative_position_cache.clear()

    def configure_stage_verification_timing(self, request_interval_s, inference_timeout_s):
        """Bound verification by one request wait plus its inference timeout."""
        interval = max(0.0, float(request_interval_s))
        timeout = max(0.0, float(inference_timeout_s))
        self.stage_verification_window_s = interval + timeout

    def install(self, strategy):
        previous_sequence = (self.strategy or {}).get("behaviour_sequence", [])
        old_player = self.strategy["player"] if self.strategy else None
        old_controls = self.strategy["controls"] if self.strategy else None
        old_localization = ((old_player or {}).get("mode"),
            _descriptor((old_player or {}).get("identity") or {})
            if (old_player or {}).get("identity") else None)
        new_localization = (strategy["player"].get("mode"),
            _descriptor(strategy["player"].get("identity") or {})
            if strategy["player"].get("identity") else None)
        localization_changed = old_player is not None and old_localization != new_localization
        old_movement = ({row["key"]: row["direction"] for row in
            old_controls.get("movement", ())} if old_controls else {})
        new_movement = {row["key"]: row["direction"] for row in
            strategy["controls"].get("movement", ())}
        pending_controls_changed = bool(self.pending and any(
            old_movement.get(key) != new_movement.get(key) for key in self.pending.keys))
        if localization_changed or pending_controls_changed:
            self.pending = None
        if localization_changed:
            self.tracking_identity_reset_reason = "player_descriptor_changed"
            self.track_id = None
            self.track_votes = ({self.track_component_id:
                self.track_votes[self.track_component_id]}
                if self.track_component_id in self.track_votes else {})
            # Action-correlated component evidence is descriptor-independent.
            # Keep it through an LLM descriptor update so reacquisition can
            # resolve the new description against existing physical identities.
            # Motion evidence belongs to physical component IDs and survives
            # descriptor changes. Decay it once on a new eligible observation.
            self.last_player_point = None
            self.motion_discovery_stage = 1
            self.motion_stage_failure_count = 0
            self._last_motion_stage_failure_token = None
            self._motion_discovery_descriptor = new_localization[1]
            self._motion_result_observation_token = None
            self._motion_result_observation_value = None
            self.tracking_confidence = 1.0
            self.inconsistent_actions = 0
            self.reacquisition_pending = False
        controls_changed = old_controls != strategy["controls"]
        if controls_changed:
            self.effects = {keys: effect for keys, effect in self.effects.items()
                if all(old_movement.get(key) == new_movement.get(key) for key in keys)}
        changed_movement_keys = {key for key in old_movement.keys() & new_movement.keys()
            if old_movement[key] != new_movement[key]}
        if (old_controls and old_controls.get("motion") !=
                strategy["controls"].get("motion")):
            changed_movement_keys.update(old_movement.keys() & new_movement.keys())
        if changed_movement_keys:
            self.movement_transitions = deque((row for row in self.movement_transitions
                if not changed_movement_keys.intersection(row.get("keys", ()))),
                maxlen=self.movement_transitions.maxlen)
            self.blocked_transition_history = deque((row for row in
                self.blocked_transition_history if not changed_movement_keys.intersection(
                    row.get("keys", ()))), maxlen=self.blocked_transition_history.maxlen)
            self.frontier_visits = {edge: visits for edge, visits in
                self.frontier_visits.items() if not changed_movement_keys.intersection(edge[1])}
            if self.navigation_graph_active or self.navigation_graph:
                self._rebuild_navigation_graph()
            else:
                self._reindex_reactive_navigation()
            self.navigation_plan = {"mode": "reactive", "keys": None, "route": ()}
        self.strategy = strategy
        next_sequence = strategy.get("behaviour_sequence", [])
        if next_sequence != previous_sequence:
            self.behaviour_sequence_state = [{"id": row["id"], "state": "pending",
                "attempts": 0, "last_action_id": None,
                "attempt_started_at_s": None, "verification_deadline_s": None,
                "verification_request_id": None, "verification_received": False,
                "verification_outcome": None}
                for row in next_sequence]
            self.behaviour_sequence_index = 0
            self.behaviour_sequence_attempts = {}
        priorities = {(row["behaviour"], _descriptor(row["target"])): row["priority"]
                      for row in strategy["guidance"]}
        class_priorities = {(row["behaviour"], row["class_id"]): row["priority"]
            for row in strategy["guidance"] if row.get("class_id")}
        self.visible = [(kind, identity, [replace(obj, semantic_priority=class_priorities[
            (kind, obj.semantic_class_id)]) if obj.semantic_class_id else obj for obj in objects
            if not obj.semantic_class_id or (kind, obj.semantic_class_id) in class_priorities],
            priority) for kind, identity, objects, priority in self.visible]
        self.visible = [(kind, identity, objects, priorities[(kind, identity)])
                        for kind, identity, objects, *_ in self.visible
                        if (kind, identity) in priorities]

    @staticmethod
    def _box_overlap(first, second):
        if first is None or second is None:
            return 0.0, 0.0
        ax, ay, aw, ah = first
        bx, by, bw, bh = second
        intersection = max(0.0, min(ax + aw, bx + bw) - max(ax, bx)) * max(
            0.0, min(ay + ah, by + bh) - max(ay, by))
        area_a, area_b = max(0.0, aw * ah), max(0.0, bw * bh)
        union = area_a + area_b - intersection
        return (intersection / union if union else 0.0,
            intersection / min(area_a, area_b) if min(area_a, area_b) else 0.0)

    @classmethod
    def _same_tracked_component(cls, player, obj, player_descriptor, descriptor):
        if (player.component_id is not None and
                player.component_id == obj.component_id):
            player_descriptor = tuple(player_descriptor or ())
            descriptor = tuple(descriptor or ())
            if player_descriptor == descriptor:
                return True
            if player.bbox is not None and obj.bbox is not None:
                _iou, contained = cls._box_overlap(player.bbox, obj.bbox)
                player_area = max(1.0, float(player.bbox[2] * player.bbox[3]))
                object_area = max(1.0, float(obj.bbox[2] * obj.bbox[3]))
                if contained >= .95 and object_area <= .5 * player_area:
                    return False
            return True
        return cls._same_physical_detection(player, obj, player_descriptor, descriptor)

    @classmethod
    def _same_physical_detection(cls, first, second, first_descriptor, second_descriptor):
        first_descriptor = tuple(first_descriptor or ())
        second_descriptor = tuple(second_descriptor or ())
        shared_component = (first.component_id is not None and
            first.component_id == second.component_id)
        if shared_component:
            return True
        appearance_compatible = False
        if first.appearance_signature is not None and second.appearance_signature is not None:
            a = np.asarray(first.appearance_signature, dtype=float)
            b = np.asarray(second.appearance_signature, dtype=float)
            denominator = hypot(float(np.linalg.norm(a)), float(np.linalg.norm(b)))
            appearance_compatible = (a.shape == b.shape and denominator > 0 and
                float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))) >= .985)
        if not appearance_compatible:
            return False
        if first.bbox is not None and second.bbox is not None:
            iou, _contained = cls._box_overlap(first.bbox, second.bbox)
            first_size = max(1.0, hypot(first.bbox[2], first.bbox[3]))
            second_size = max(1.0, hypot(second.bbox[2], second.bbox[3]))
            size_ratio = max(first_size, second_size) / min(first_size, second_size)
            centre_distance = dist(first.point, second.point)
            compatible_geometry = (size_ratio <= 1.35 and
                centre_distance <= max(3.0, min(first_size, second_size) * .25) and
                (iou >= .35 or centre_distance <= 2.0))
        else:
            size_ratio = max(first.size, second.size, 1.0) / max(
                min(first.size, second.size), 1.0)
            compatible_geometry = (size_ratio <= 1.3 and
                dist(first.point, second.point) <= max(3.0,
                    min(first.size, second.size) * .25))
        return compatible_geometry

    @classmethod
    def _deduplicate_visible_targets(cls, groups):
        """Keep one descriptor-guidance row for each overlapping physical detection."""
        instances = []
        spatial_cells = {}
        instance_cells = []
        shared_components = {}
        cell_size = 16.0
        for kind, descriptor, objects, priority in groups:
            for obj in objects:
                row = (kind, descriptor, obj, priority)
                extent = max(float(obj.size),
                    hypot(float(obj.bbox[2]), float(obj.bbox[3]))
                        if obj.bbox is not None else 0.0)
                radius = max(3.0, extent * .25)
                min_x = floor((obj.point[0] - radius) / cell_size)
                max_x = floor((obj.point[0] + radius) / cell_size)
                min_y = floor((obj.point[1] - radius) / cell_size)
                max_y = floor((obj.point[1] + radius) / cell_size)
                nearby = set()
                for cell_x in range(min_x, max_x + 1):
                    for cell_y in range(min_y, max_y + 1):
                        nearby.update(spatial_cells.get((cell_x, cell_y), ()))
                component_key = (obj.component_id if obj.component_id is not None else
                    (obj.id, tuple(obj.detector_provenance))
                    if obj.detector_provenance is not None else None)
                if obj.semantic_class_id:
                    component_key = (kind, obj.semantic_class_id, _component_id(obj))
                    nearby = set()
                if component_key in shared_components:
                    nearby.add(shared_components[component_key])
                duplicate = (shared_components.get(component_key)
                    if component_key is not None else None)
                if duplicate is None:
                    duplicate = next((index for index in sorted(nearby)
                    if not instances[index][2].semantic_class_id and
                    cls._same_physical_detection(instances[index][2], obj,
                        instances[index][1], descriptor)), None)
                if duplicate is None:
                    index = len(instances)
                    instances.append(row)
                    cell = (floor(obj.point[0] / cell_size),
                        floor(obj.point[1] / cell_size))
                    instance_cells.append(cell)
                    spatial_cells.setdefault(cell, set()).add(index)
                    if component_key is not None:
                        shared_components.setdefault(component_key, index)
                elif (priority, obj.confidence) > (
                        instances[duplicate][3], instances[duplicate][2].confidence):
                    previous_obj = instances[duplicate][2]
                    previous_component = (previous_obj.component_id
                        if previous_obj.component_id is not None else
                        (previous_obj.id, tuple(previous_obj.detector_provenance))
                        if previous_obj.detector_provenance is not None else None)
                    instances[duplicate] = row
                    cell = (floor(obj.point[0] / cell_size),
                        floor(obj.point[1] / cell_size))
                    previous_cell = instance_cells[duplicate]
                    if cell != previous_cell:
                        spatial_cells[previous_cell].discard(duplicate)
                        spatial_cells.setdefault(cell, set()).add(duplicate)
                        instance_cells[duplicate] = cell
                    if (previous_component is not None and
                            shared_components.get(previous_component) == duplicate):
                        shared_components.pop(previous_component, None)
                    if component_key is not None:
                        shared_components.setdefault(component_key, duplicate)
        by_group = {}
        for kind, descriptor, obj, priority in instances:
            by_group.setdefault((kind, descriptor, priority), []).append(obj)
        return [(kind, descriptor, objects, priority)
            for (kind, descriptor, priority), objects in by_group.items()]

    def visual_candidates(self, observation_id):
        """Discover screenshot-scoped candidates independently of strategy guidance."""
        rows = {}

        def add_candidate(obj, descriptor, behaviour=None):
            component_id = obj.component_id
            key = (component_id if component_id is not None else
                (tuple(descriptor), obj.id))
            if obj.bbox is None:
                x, y = obj.point
                diameter = max(2, int(round(obj.size)))
                bbox = (int(round(x - diameter / 2)),
                    int(round(y - diameter / 2)), diameter, diameter)
            else:
                bbox = tuple(int(value) for value in obj.bbox)
            descriptor_row = dict(zip(("colour", "shape", "size"), descriptor))
            row = rows.setdefault(key, {"detector_id": int(obj.id),
                "component_id": component_id, "descriptor": descriptor_row,
                "descriptors": [], "bbox": list(bbox),
                "centre": [round(float(obj.point[0]), 2),
                    round(float(obj.point[1]), 2)],
                "confidence": round(float(obj.confidence), 3),
                "displacement": (list(obj.displacement)
                    if obj.displacement is not None else None),
                "velocity": [round(float(value), 3) for value in obj.velocity],
                "behaviours": [], "observation_id": str(observation_id),
                "source_observation_id": obj.source_observation_id,
                "detected_at": obj.detected_at,
                "reused_unchanged": obj.reused_unchanged})
            if descriptor_row not in row["descriptors"]:
                row["descriptors"].append(descriptor_row)
            if behaviour is not None and behaviour not in row["behaviours"]:
                row["behaviours"].append(behaviour)

        for behaviour, descriptor, objects, _priority in self.visible:
            for obj in objects:
                add_candidate(obj, descriptor, behaviour)
        player = self.player
        player_descriptor = (self.strategy or {}).get("player", {}).get("identity")
        player_descriptor = (_descriptor(player_descriptor)
            if isinstance(player_descriptor, dict) else None)
        if player is not None and player_descriptor is not None:
            descriptor = player_descriptor
            box = player.bbox or (int(player.point[0] - max(2, player.size) / 2),
                int(player.point[1] - max(2, player.size) / 2),
                max(2, int(player.size)), max(2, int(player.size)))
            add_candidate(player, descriptor, "player")
        if self.candidate_frame is not None:
            context = self._current_perception_context or {}
            for obj in self.detector.observe_components(self.candidate_frame,
                    hsv=context.get("hsv"), now=self.now,
                    observation_id=str(observation_id),
                    component_cache=context.get("component_cache"),
                    template_mask_cache=context.get("template_mask_cache"),
                    appearance_cache=context.get("appearance_cache"),
                    template_gray_cache=context.get("template_gray_cache")):
                descriptor = obj.detector_provenance or ("black", None, None)
                add_candidate(obj, descriptor)
        ordered = sorted(rows.items(), key=lambda item: (
            item[1]["bbox"][1], item[1]["bbox"][0],
            item[1].get("component_id") or item[1]["detector_id"]))[:48]
        return [{"candidate_id": f"c{index}", **row}
            for index, (_key, row) in enumerate(ordered, start=1)]

    def register_semantic_objects(self, semantic_objects, candidates, bgr):
        """Bind VLM labels to the submitted candidates and learn CPU templates."""
        by_id = {row["candidate_id"]: row for row in candidates}
        accepted_component_ids = {int(by_id[row["candidate_id"]]["component_id"])
            for row in semantic_objects if row.get("candidate_id") in by_id and
            by_id[row["candidate_id"]].get("component_id") is not None}
        height, width = bgr.shape[:2]
        for row in semantic_objects:
            candidate_id = row.get("candidate_id")
            source = by_id.get(candidate_id) if candidate_id is not None else None
            # The descriptor is tied to the exact screenshot candidate. The VLM
            # supplies its semantics; it cannot silently relabel the visual track.
            target = source["descriptor"] if source is not None else row.get("target")
            if not isinstance(target, dict):
                continue
            descriptor = _descriptor(target)
            box = row.get("bbox_normalized")
            detector_id = source.get("detector_id") if source is not None else None
            if box is None and source is not None:
                box = [value / (width if index % 2 == 0 else height)
                    for index, value in enumerate(source["bbox"])]
            if box is None:
                continue
            x, y, box_width, box_height = map(float, box)
            pixel_box = (round(x * width), round(y * height),
                max(1, round(box_width * width)), max(1, round(box_height * height)))
            component_id = (int(source["component_id"])
                if source is not None and source.get("component_id") is not None else None)
            self.detector.learn_appearance(bgr, descriptor, pixel_box,
                track_id=detector_id)
            if component_id is None:
                continue
            record = self.detector.component_memory.setdefault(component_id, {
                "component_id": component_id,
                "bbox": tuple(source.get("bbox", pixel_box)) if source else pixel_box,
                "colour": descriptor[0], "descriptor": descriptor,
                "descriptors": (descriptor,), "first_seen_observation": str(self.observation_id),
                "last_seen_observation": self.now,
                "last_seen_observation_id": str(self.observation_id),
                "source_observation_id": str(self.observation_id),
                "detected_at": self.now, "semantics": {}})
            semantics = record.setdefault("semantics", {})
            semantics[tuple(descriptor)] = {
                "object_type": row["object_type"],
                "gameplay_role": row["gameplay_role"],
                "behaviour": row["behaviour"], "priority": row["priority"],
                "action_name": row.get("action_name"),
                "candidate_id": candidate_id,
                "source_observation_id": str(self.observation_id),
                "updated_at": float(self.now)}
            llm_descriptors = list(record.get("llm_descriptors", ()))
            if tuple(descriptor) not in llm_descriptors:
                llm_descriptors.append(tuple(descriptor))
            record["llm_descriptors"] = tuple(llm_descriptors)
            record["llm_descriptor"] = tuple(descriptor)
        for component_id in accepted_component_ids:
            record = self.detector.component_memory.get(component_id)
            if record is not None:
                record["semantics_updated_at"] = float(self.now)

    def reset_episode_context(self):
        """Clear episode observations while retaining learned mechanics estimates."""
        self.detector = Detector()
        self.environment_regions = ()
        self.candidate_frame = None
        self._current_perception_context = None
        self.player = None
        self.visible = []
        self.cursor = None
        self.pending = None
        self.blocked.clear()
        self.movement_transitions.clear()
        self.oscillating_edges.clear()
        self._reset_navigation()
        self.target_failures.clear()
        self.target_failure_positions.clear()
        self.action_targets.clear()
        self.unlocalized_action_ids.clear()
        self.pending_achievement_confirmations.clear()
        self.measurement_confirmed_actions.clear()
        self.measurement_failed_targets.clear()
        self.resource_measurement_values.clear()
        self.latest_indicator_changes.clear()
        self.latest_indicator_progress_evidence.clear()
        self.last_action_outcome = None
        self.last_action_outcome_action_id = None
        self.action_outcomes.clear()
        self.action_target_outcomes.clear()
        self.behaviour_sequence_state.clear()
        self.behaviour_sequence_index = 0
        sequence = (self.strategy or {}).get("behaviour_sequence", ())
        self.behaviour_sequence_state = [{"id": row["id"], "state": "pending",
            "attempts": 0, "last_action_id": None, "attempt_started_at_s": None,
            "verification_deadline_s": None, "verification_request_id": None,
            "verification_received": False, "verification_outcome": None}
            for row in sequence]
        self.behaviour_sequence_attempts.clear()
        self.last_stage_action_id = None
        self.last_evaluated_targets = ()
        self.evidence.clear()
        self.track_id = None
        self.track_component_id = None
        self.track_votes.clear()
        self.action_intervals.clear()
        self.last_descriptor_action_alignment = 0.0
        self.last_descriptor_continuity_confirmed = False
        self.motion_votes.clear()
        self.motion_id = None
        self._last_motion_vote_observation_token = None
        self._last_player_vote_observation_token = None
        self.motion_discovery_stage = 1
        self.motion_stage_failure_count = 0
        self._last_motion_stage_failure_token = None
        self._motion_discovery_descriptor = None
        self._motion_result_observation_token = None
        self._motion_result_observation_value = None
        self.player_hypotheses.clear()
        self.motion_baseline_observed = False
        self.localization_source = None
        self.last_step = None
        self.last_player_point = None
        self.tracking_confidence = 1.0
        self.inconsistent_actions = 0
        self.reacquisition_pending = False
        self.selected_target = None
        self.selected_target_resource_urgent = False
        self.selected_target_point = None
        self.selected_target_size = 0.0
        self.target_misses.clear()
        self.resolved_targets.clear()
        self.resolved_target_points.clear()
        self.target_progress.clear()
        self.previous_gray = None
        self.environment_displacement = None
        self.environment_motion_confidence = 0.0
        self.motion_state = {"velocity": (0.0, 0.0), "heading_rad": None}
        self.tracking_identity_reset_reason = "episode_context_reset"
        # Keep self.strategy, validated movement effects, and learned reliability.

    def _store_achievement_confirmation(self, identity, action_id, evidence):
        action_id = str(action_id or "unknown")
        pending = self.pending_achievement_confirmations.setdefault(identity, {})
        prior = pending.get(action_id, {})
        stored = {**prior, **evidence}
        expiry = stored.get("expires_at_s")
        if not isinstance(expiry, (int, float)) or not isfinite(float(expiry)):
            stored["expires_at_s"] = float(self.now) + float(
                self.stage_verification_window_s)
        pending[action_id] = stored
        return stored

    def _expire_pending_achievement_confirmations(self, now_s):
        """Expire achievement confirmations without discarding execution evidence."""
        now_s = float(now_s)
        for identity, pending in tuple(self.pending_achievement_confirmations.items()):
            for action_id, evidence in tuple(pending.items()):
                expiry = evidence.get("expires_at_s")
                if not isinstance(expiry, (int, float)) or not isfinite(float(expiry)):
                    evidence["expires_at_s"] = now_s + float(self.stage_verification_window_s)
                elif float(expiry) <= now_s:
                    pending.pop(action_id, None)
            if not pending:
                self.pending_achievement_confirmations.pop(identity, None)

    def _reassociate_target_identity(self, previous, current):
        """Move behaviour state across descriptor changes for one physical component."""
        if previous == current:
            return True
        if (not isinstance(previous, tuple) or not isinstance(current, tuple) or
                len(previous) != 3 or len(current) != 3 or
                previous[0] != current[0] or
                (isinstance(previous[1], str) or isinstance(current[1], str)) and
                (previous[1] != current[1] or self.detector._resolve_component_alias(
                    previous[2]) != current[2]) or
                (not isinstance(previous[1], str) and not isinstance(current[1], str) and
                    previous[2] != current[2])):
            return False

        for attribute in ("target_misses", "target_failures",
                "target_failure_positions", "target_progress",
                "resolved_target_points", "pending_achievement_confirmations"):
            state = getattr(self, attribute)
            if previous not in state:
                continue
            old_value = state.pop(previous)
            if current not in state:
                state[current] = old_value
            elif attribute == "pending_achievement_confirmations":
                state[current] = {**old_value, **state[current]}
            elif attribute == "target_progress":
                merged = {**old_value, **state[current]}
                for field in ("initial_distance", "best_distance"):
                    values = [value.get(field) for value in (old_value,
                        state[current]) if isinstance(value.get(field), (int, float))]
                    if values:
                        merged[field] = min(values)
                values = [value.get("cumulative_progress", 0.0) for value in
                    (old_value, state[current])]
                merged["cumulative_progress"] = max(values)
                state[current] = merged
            elif attribute in {"target_misses", "target_failures"}:
                state[current] = max(old_value, state[current])
            elif attribute == "resolved_target_points":
                state[current] = old_value
        if previous in self.resolved_targets:
            self.resolved_targets.discard(previous)
            self.resolved_targets.add(current)
        for action_id, identities in tuple(self.action_targets.items()):
            if previous in identities:
                self.action_targets[action_id] = tuple(
                    current if identity == previous else identity
                    for identity in identities)
        for outcomes in self.action_target_outcomes.values():
            if previous in outcomes:
                outcomes.setdefault(current, outcomes.pop(previous))
        if self.selected_target == previous:
            self.selected_target = current
        return True

    def _reassociate_component_target_state(self, kind, component_id, current):
        """Move retained state for this behaviour/component to its current descriptor."""
        identities = set()
        for attribute in ("target_misses", "target_failures",
                "target_failure_positions", "target_progress",
                "resolved_target_points", "pending_achievement_confirmations"):
            identities.update(getattr(self, attribute))
        identities.update(self.resolved_targets)
        if self.selected_target is not None:
            identities.add(self.selected_target)
        for action_targets in self.action_targets.values():
            identities.update(action_targets)
        for previous in sorted(identities, key=repr):
            if (previous != current and isinstance(previous, tuple) and
                    len(previous) == 3 and previous[0] == kind and
                    self.detector._resolve_component_alias(previous[2]) == component_id):
                self._reassociate_target_identity(previous, current)

    def movement_keys(self, step):
        bindings = (self.strategy["controls"]["movement"] if self.strategy else
            tuple({"key": key} for key in self.bootstrap_movement_bindings))
        return tuple(sorted(key for key in step.get("keys", ())
                            if any(key == row["key"] for row in bindings)))

    def _movement_bindings(self):
        if self.strategy:
            return self.strategy["controls"]["movement"]
        return tuple({"key": key, "direction": direction}
            for key, direction in self.bootstrap_movement_bindings.items())

    def _mouse_movement_target(self, step):
        """Return a pixel target for mouse actions that can express movement."""
        if not isinstance(step, dict):
            return None
        buttons = set(step.get("mouse_buttons") or ())
        movement_buttons = {row.get("mouse_button") for row in self._movement_bindings()
            if isinstance(row, dict) and row.get("mouse_button")}
        # Right-click-to-move is common in unfamiliar games without a declared
        # mouse movement binding. Repeated displacement correlation remains the
        # identity check, so this is only a directional hypothesis from one input.
        if not (buttons & (movement_buttons | {"right"})):
            return None
        position = step.get("mouse_position")
        if (not isinstance(position, (tuple, list)) or len(position) != 2 or
                not all(isinstance(value, (int, float)) and isfinite(float(value))
                    for value in position) or not all(0.0 <= float(value) <= 1.0
                        for value in position)):
            return None
        width, height = self.viewport
        if width <= 0 or height <= 0:
            return None
        return float(position[0]) * width, float(position[1]) * height

    @staticmethod
    def _displacement_matches_interval(item, action_interval):
        if action_interval is None:
            return True
        start = item.displacement_start_at
        end = item.displacement_end_at
        if not isinstance(start, (int, float)) or not isinstance(end, (int, float)):
            return False
        action_start, action_end = action_interval
        return (float(end) >= float(action_start) - .05 and
            float(start) <= float(action_end) + .05 and float(end) >= float(start))

    def _motion_displacement_bounds(self, item, frame_shape=None):
        """Scale motion gates to source pixels and the measured observation gap."""
        if frame_shape is None:
            width, height = self.viewport
        else:
            height, width = frame_shape[:2]
        scale = max(.25, float(width) / 1280.0, float(height) / 720.0)
        start, end = item.displacement_start_at, item.displacement_end_at
        sample_s = (max(.03, float(end) - float(start))
            if isinstance(start, (int, float)) and isinstance(end, (int, float))
            else .2)
        interval_scale = max(.25, sample_s / .2)
        minimum = max(.5, 1.7 * scale * min(1.0, interval_scale))
        maximum = 45.0 * scale * max(1.0, interval_scale)
        return minimum, maximum

    @staticmethod
    def _localization_candidate_payload(item, source, *, candidate_id=None,
            bbox_scale=1.0, displacement_scale=1.0):
        bbox = (list(item.bbox) if item.bbox is not None else None)
        displacement = (list(item.displacement)
            if item.displacement is not None else None)
        if bbox is not None and bbox_scale != 1.0:
            bbox = [float(value) * bbox_scale for value in bbox]
        if displacement is not None and displacement_scale != 1.0:
            displacement = [float(value) * displacement_scale for value in displacement]
        provenance = item.detector_provenance
        return {"candidate_id": _component_id(item) if candidate_id is None else candidate_id,
            "candidate_source": source,
            "detector_provenance": (list(provenance) if provenance is not None else None),
            "bbox": bbox, "confidence": float(item.confidence),
            "displacement": displacement}

    def _player(self, objects, keys, action_interval=None, *, mouse_target=None,
            previous_player_point=None, frame_shape=None):
        self.last_descriptor_continuity_confirmed = False
        self._sync_player_hypothesis_ids()
        if self.track_component_id is not None:
            self.track_component_id = self.detector._resolve_component_alias(
                self.track_component_id)
        retained_identity = (self.track_component_id if self.track_component_id is not None
            else self.track_id)
        # Keep evidence across brief occlusion, but let absent components lose
        # influence at the same per-observation rate as present tracks.
        vote_token = (self.observation_id if self.observation_id is not None
            else float(self.now))
        eligible_observation = self._eligible_movement_observation(
            objects, keys, action_interval, frame_shape=frame_shape,
            mouse_target=mouse_target)
        new_observation = (eligible_observation and
            vote_token != self._last_player_vote_observation_token)
        if new_observation:
            self.track_votes = {identity: score * .85
                for identity, score in self.track_votes.items()}
            self._last_player_vote_observation_token = vote_token
        if not objects:
            self.last_descriptor_action_alignment = 0.0
            return None
        if previous_player_point is None:
            previous_player_point = self.last_player_point
        vectors = self.strategy["controls"]["movement"]
        direction = np.sum([DIRECTION[row["direction"]] for row in vectors
                            if row["key"] in keys], axis=0) if keys else None
        self.last_descriptor_action_alignment = 0.0
        votes = {}
        for item in objects:
            identity = (item.component_id if item.component_id is not None else item.id)
            prior = self.track_votes.get(identity, 0.0)
            alignment = None
            temporal_match = self._displacement_matches_interval(item, action_interval)
            item_direction = direction
            if (item_direction is None and mouse_target is not None and
                    item.displacement is not None):
                previous_point = tuple(point - delta for point, delta in
                    zip(item.point, item.displacement))
                toward_target = tuple(target - point for target, point in
                    zip(mouse_target, previous_point))
                target_distance = hypot(*toward_target)
                if target_distance > 1.0:
                    item_direction = np.asarray(toward_target, dtype=float) / target_distance
            if (temporal_match and item_direction is not None and
                    hypot(*item_direction) and item.displacement is not None):
                delta = np.asarray(item.displacement, dtype=float)
                if hypot(*delta) >= 2:
                    alignment = float(np.dot(item_direction, delta) /
                        (hypot(*item_direction) * hypot(*delta)))
            descriptor_confidence = min(1.0, max(0.0, float(item.confidence)))
            evidence_weight = .5 + .5 * descriptor_confidence
            correlated_vote = (max(0.0, alignment) * evidence_weight
                if new_observation and action_interval is not None and
                    alignment is not None and alignment >= .45 else 0.0)
            votes[identity] = prior + correlated_vote
            hypothesis = self.player_hypotheses.setdefault(identity, {
                "component_id": identity, "descriptor_confidence": 0.0,
                "latest_position": None, "displacement_alignment": None,
                "movement_evidence": 0.0, "observation_id": None,
                "bbox": None})
            hypothesis.update({"descriptor_confidence": descriptor_confidence,
                "latest_position": tuple(map(float, item.point)),
                "displacement_alignment": alignment,
                "movement_evidence": votes[identity],
                "observation_id": item.observation_id or self.observation_id,
                "bbox": item.bbox})
            if self._localization_diagnostics_enabled:
                motion_value = self.motion_votes.get(identity)
                details = self._localization_candidate_payload(item, "descriptor")
                details.update({"tracking_votes": votes[identity],
                    "motion_votes": motion_value[0] if isinstance(motion_value, tuple) else None,
                    "action_alignment": alignment,
                    "temporal_correlation": (bool(temporal_match)
                        if action_interval is not None else None)})
                details["temporal_correlation_checked"] = action_interval is not None
                self._localization_candidate_details[
                    f"descriptor:{item.id}:{identity}"] = details
        self.track_votes.update(votes)
        if ((direction is not None and hypot(*direction)) or mouse_target is not None):
            correlated = []
            for item in objects:
                if (not self._displacement_matches_interval(item, action_interval) or
                        item.displacement is None or hypot(*item.displacement) < 2):
                    continue
                if retained_identity is not None and _component_id(item) != retained_identity:
                    minimum, maximum = self._motion_displacement_bounds(item, frame_shape)
                    if action_interval is None or not minimum <= hypot(*item.displacement) <= maximum:
                        continue
                delta = np.asarray(item.displacement, dtype=float)
                item_direction = direction
                if item_direction is None:
                    previous_point = tuple(point - movement for point, movement in
                        zip(item.point, item.displacement))
                    toward_target = tuple(target - point for target, point in
                        zip(mouse_target, previous_point))
                    target_distance = hypot(*toward_target)
                    if target_distance <= 1.0:
                        continue
                    item_direction = np.asarray(toward_target, dtype=float) / target_distance
                alignment = float(np.dot(item_direction, delta) /
                    (hypot(*item_direction) * hypot(*delta)))
                if alignment >= .45:
                    correlated.append((alignment, item))
            if correlated:
                correlated.sort(key=lambda row: (self.track_votes.get(
                    row[1].component_id if row[1].component_id is not None else
                    row[1].id, 0.0),
                    row[0], row[1].confidence), reverse=True)
                best_alignment, best = correlated[0]
                runner = correlated[1] if len(correlated) > 1 else None
                if runner is None or best_alignment - runner[0] >= .12 or best.confidence > runner[1].confidence:
                    self.last_descriptor_action_alignment = best_alignment
                    identity = (best.component_id if best.component_id is not None
                        else best.id)
                    if self.track_votes.get(identity, 0.0) >= 1.5:
                        self.track_id = best.id
                        self.track_component_id = identity
                    return best
        if len(objects) == 1:
            identity = (objects[0].component_id if objects[0].component_id is not None
                else objects[0].id)
            frame_height = (int(frame_shape[0]) if frame_shape is not None else 0)
            top_edge_hud_candidate = (frame_height > 0 and
                objects[0].bbox is not None and
                float(objects[0].bbox[1] + objects[0].bbox[3]) <=
                    .08 * frame_height)
            if (retained_identity is None and top_edge_hud_candidate and
                    self.last_descriptor_action_alignment < .45):
                # A stationary singleton in the screen's top status band is
                # not sufficient to establish the player identity. The
                # action-correlated path above can still localize a real player
                # that occupies the same region.
                self._localization_rejection_reason = "unverified_status_band_candidate"
                return None
            if retained_identity is not None and identity != retained_identity:
                self._localization_rejection_reason = "unverified_player_identity_change"
                return None
            continuity_limit = max(36.0, 2.0 * max(18.0, objects[0].size))
            self.last_descriptor_continuity_confirmed = bool(
                previous_player_point is not None and
                identity == (self.track_component_id if self.track_component_id is not None
                    else self.track_id) and
                dist(objects[0].point, previous_player_point) <= continuity_limit)
            if self.track_id not in {item.id for item in objects}:
                self.track_id = objects[0].id
            if objects[0].component_id is not None:
                self.track_component_id = objects[0].component_id
            return objects[0]
        tracked = next((item for item in objects if
            (self.track_component_id is not None and
                item.component_id == self.track_component_id) or
            (self.track_component_id is None and item.id == self.track_id)), None)
        if tracked is not None and previous_player_point is not None:
            continuity_limit = max(36.0, 2.0 * max(18.0, tracked.size))
            if dist(tracked.point, previous_player_point) <= continuity_limit:
                self.last_descriptor_continuity_confirmed = True
                self.track_id = tracked.id
                if tracked.component_id is not None:
                    self.track_component_id = tracked.component_id
                return tracked
        tracked_identity = (tracked.component_id if tracked is not None and
            tracked.component_id is not None else tracked.id if tracked is not None else None)
        if (tracked is not None and self.track_votes.get(tracked_identity, 0.0) >= 1.5):
            return tracked
        ranked = sorted(objects, key=lambda obj: self.track_votes[
            obj.component_id if obj.component_id is not None else obj.id], reverse=True)
        first_identity = ranked[0].component_id if ranked[0].component_id is not None else ranked[0].id
        second_identity = ranked[1].component_id if ranked[1].component_id is not None else ranked[1].id
        if self.track_votes[first_identity] - self.track_votes[second_identity] >= .85:
            self.track_id = ranked[0].id
            self.track_component_id = first_identity
            return ranked[0]
        return None

    def _eligible_movement_observation(self, objects, keys, action_interval, *,
            frame_shape=None, mouse_target=None):
        """Whether this observation contains displacement for a confirmed action."""
        if action_interval is None or not (keys or mouse_target is not None):
            return False
        for item in objects or ():
            delta = item.displacement
            if (delta is None or not self._displacement_matches_interval(
                    item, action_interval)):
                continue
            minimum, maximum = self._motion_displacement_bounds(item, frame_shape)
            magnitude = hypot(*delta)
            if minimum <= magnitude <= maximum:
                return True
        return False

    def _sync_player_hypothesis_ids(self):
        """Migrate CPU evidence when registry identities are reconciled."""
        aliases = getattr(self.detector, "component_id_aliases", {})
        if not aliases:
            return
        for source in tuple(aliases):
            target = self.detector._resolve_component_alias(source)
            if source == target:
                continue
            if source in self.motion_votes:
                old_score, old_history = self.motion_votes.pop(source)
                score, history = self.motion_votes.get(target, (0.0, frozenset()))
                self.motion_votes[target] = (max(score, old_score),
                    frozenset(history) | frozenset(old_history))
            if source in self.track_votes:
                self.track_votes[target] = max(self.track_votes.get(target, 0.0),
                    self.track_votes.pop(source))
            if source in self.player_hypotheses:
                old = self.player_hypotheses.pop(source)
                current = self.player_hypotheses.get(target, {})
                self.player_hypotheses[target] = {**old, **current,
                    "component_id": target,
                    "movement_evidence": max(old.get("movement_evidence", 0.0),
                        current.get("movement_evidence", 0.0))}
            if self.track_component_id == source:
                self.track_component_id = target
            if self.motion_id == source:
                self.motion_id = target

    def _motion_player(self, frame, keys, action_interval=None,
                       operation_timings_ms=None, mouse_target=None):
        """Recover a visual identity from repeatedly input-correlated components."""
        context = self._motion_preprocess_context
        reuse_observation = (context is not None and
            context.get("frame") is frame)
        observation_token = (self.observation_id if self.observation_id is not None
            else (float(self.now), tuple(action_interval or ()), tuple(keys)))
        if observation_token == self._motion_result_observation_token:
            return self._motion_result_observation_value
        small = frame
        hsv = (context["hsv"] if reuse_observation else
            cv2.cvtColor(small, cv2.COLOR_BGR2HSV))
        component_cache = (context["component_cache"] if reuse_observation else {})
        template_mask_cache = (context["template_mask_cache"] if reuse_observation else {})
        template_gray_cache = (context["template_gray_cache"] if reuse_observation else {})
        appearance_cache = (context["appearance_cache"] if reuse_observation else {})
        pipeline_profile = (context.get("pipeline_profile")
            if context is not None else None)
        shared_candidates = (context.get("shared_candidates")
            if reuse_observation else None)
        stage = (int(context.get("discovery_stage", 4))
            if reuse_observation else 4)
        primary_colours = (tuple(context.get("colours", COLOURS))
            if reuse_observation else COLOURS)
        registered_colours = (tuple(context.get("registered_colours", ()))
            if reuse_observation else ())
        candidates = list(shared_candidates or ())
        discovered_colours = set(primary_colours)
        expected_direction = None
        movement = self._movement_bindings() if keys else ()
        if movement:
            expected_direction = tuple(sum(DIRECTION[row["direction"]][axis]
                for row in movement if row["key"] in keys) for axis in (0, 1))

        def provisional_matches_action(item):
            delta = item.displacement
            if (item.component_id is None or delta is None or
                    not self._displacement_matches_interval(item, action_interval)):
                return False
            minimum, maximum = self._motion_displacement_bounds(item, frame.shape)
            magnitude = hypot(*delta)
            direction = expected_direction
            if direction is None and mouse_target is not None:
                previous_point = tuple(point - shift for point, shift in
                    zip(item.point, delta))
                toward_target = tuple(target - point for target, point in
                    zip(mouse_target, previous_point))
                target_distance = hypot(*toward_target)
                direction = (tuple(value / target_distance for value in toward_target)
                    if target_distance > 1.0 else None)
            alignment = (sum(a * b for a, b in zip(delta, direction)) /
                (magnitude * hypot(*direction)) if direction is not None and
                    magnitude > 0 and hypot(*direction) > 0 else -1.0)
            return minimum <= magnitude <= maximum and alignment >= .78

        def discover(colours):
            if not colours:
                return []
            lightweight = self.detector.observe_components(small, hsv=hsv,
                now=self.now, observation_id=self.observation_id,
                colours=colours, track=False, associate_lightweight=True,
                operation_timings_ms=operation_timings_ms,
                component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                template_gray_cache=template_gray_cache,
                appearance_cache=appearance_cache,
                pipeline_profile=pipeline_profile, profile_stage="p04")
            # Unchanged or action-incompatible components keep only lightweight
            # registry positions. Full appearance and tracking work is reserved
            # for candidates with fresh, interval-valid, aligned displacement.
            eligible_ids = {self.detector._resolve_component_alias(
                int(item.component_id)) for item in lightweight
                if provisional_matches_action(item)}
            if not eligible_ids:
                return []
            return list(self.detector.observe_components(small, hsv=hsv,
                now=self.now, observation_id=self.observation_id,
                colours=colours, track=True, component_ids=eligible_ids,
                operation_timings_ms=operation_timings_ms,
                component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                template_gray_cache=template_gray_cache,
                appearance_cache=appearance_cache,
                pipeline_profile=pipeline_profile, profile_stage="p04"))

        if stage >= 2:
            player_colour_candidates = discover(primary_colours)
            candidates.extend(player_colour_candidates)
        if stage >= 3:
            stage_three_colours = tuple(colour for colour in registered_colours
                if colour not in discovered_colours)
            registered_candidates = discover(stage_three_colours)
            candidates.extend(registered_candidates)
            discovered_colours.update(stage_three_colours)
        if stage >= 4:
            remaining_colours = tuple(colour for colour in COLOURS
                if colour not in discovered_colours)
            expanded_candidates = discover(remaining_colours)
            candidates.extend(expanded_candidates)
        current_by_id = {}
        for item in candidates:
            identity = int(_component_id(item))
            previous = current_by_id.get(identity)
            current_is_fresher = (item.displacement is not None and
                self._displacement_matches_interval(item, action_interval))
            previous_is_fresher = (previous is not None and
                previous.displacement is not None and
                self._displacement_matches_interval(previous, action_interval))
            if previous is None or current_is_fresher and not previous_is_fresher:
                current_by_id[identity] = item
        candidates = list(current_by_id.values())
        def explains_action(item):
            delta = item.displacement
            if (action_interval is None or delta is None or
                    not self._displacement_matches_interval(item, action_interval)):
                return False
            minimum, maximum = self._motion_displacement_bounds(item, frame.shape)
            magnitude = hypot(*delta)
            direction = expected_direction
            if direction is None and mouse_target is not None:
                previous_point = tuple(point - movement for point, movement in
                    zip(item.point, delta))
                toward_target = tuple(target - point for target, point in
                    zip(mouse_target, previous_point))
                target_distance = hypot(*toward_target)
                direction = (tuple(value / target_distance for value in toward_target)
                    if target_distance > 1.0 else None)
            alignment = (sum(a * b for a, b in zip(delta, direction)) /
                (magnitude * hypot(*direction)) if direction is not None and
                    magnitude > 0 and hypot(*direction) > 0 else -1.0)
            return minimum <= magnitude <= maximum and alignment >= .78
        has_action_evidence = any(explains_action(item) for item in candidates)
        eligible_observation = self._eligible_movement_observation(candidates,
            keys, action_interval, frame_shape=frame.shape,
            mouse_target=mouse_target)
        new_observation = bool(eligible_observation and observation_token !=
            self._last_motion_vote_observation_token)
        if new_observation:
            self.motion_votes = {identity: (score * .87, history)
                for identity, (score, history) in self.motion_votes.items()}
            self._last_motion_vote_observation_token = observation_token
        if eligible_observation:
            directions = self._movement_bindings()
            direction = (tuple(sum(DIRECTION[row["direction"]][axis] for row in directions
                                   if row["key"] in keys) for axis in (0, 1))
                if keys else None)
            if ((direction is not None and hypot(*direction)) or
                    mouse_target is not None):
                observed_ids = {_component_id(item) for item in candidates}
                votes = dict(self.motion_votes)
                for item in candidates:
                    delta = item.displacement
                    identity = _component_id(item)
                    score, history = self.motion_votes.get(identity, (0.0, frozenset()))
                    item_direction = direction
                    if (item_direction is None and mouse_target is not None and
                            delta is not None):
                        previous_point = tuple(point - movement for point, movement in
                            zip(item.point, delta))
                        toward_target = tuple(target - point for target, point in
                            zip(mouse_target, previous_point))
                        target_distance = hypot(*toward_target)
                        if target_distance > 1.0:
                            item_direction = tuple(value / target_distance
                                for value in toward_target)
                    minimum_displacement, maximum_displacement = \
                        self._motion_displacement_bounds(item, frame.shape)
                    if (new_observation and action_interval is not None and
                            item_direction is not None and
                            hypot(*item_direction) > 0 and
                            self._displacement_matches_interval(item, action_interval) and
                            delta is not None and minimum_displacement <=
                                hypot(*delta) <= maximum_displacement):
                        alignment = sum(a * b for a, b in zip(delta, item_direction)) / (
                            hypot(*delta) * hypot(*item_direction))
                        if alignment >= .78:
                            score += 1.0
                            vote_direction = (direction if direction is not None else
                                tuple(round(value, 2) for value in item_direction))
                            history = history | {vote_direction}
                        elif alignment <= -.50:
                            score -= .85
                    votes[identity] = score, history
                self.motion_votes = votes
                ranked = sorted(candidates, key=lambda item: votes[
                    _component_id(item)][0], reverse=True)
                if ranked:
                    first = ranked[0]
                    identity = _component_id(first)
                    score, history = votes[identity]
                    runner = next((item for item in ranked[1:]
                        if _component_id(item) != identity), None)
                    if (score >= 1.8 and len(history) >= 2 and
                            (runner is None or score - votes[_component_id(runner)][0] >= .55)):
                        self.motion_id = identity
        if self._localization_diagnostics_enabled:
            diagnostics_started_at = (time.perf_counter()
                if pipeline_profile is not None else None)
            for item in candidates:
                identity = _component_id(item)
                score, history = self.motion_votes.get(identity, (0.0, frozenset()))
                delta = item.displacement
                temporal_match = self._displacement_matches_interval(item, action_interval)
                alignment = None
                direction = (tuple(sum(DIRECTION[row["direction"]][axis]
                    for row in self._movement_bindings()
                    if row["key"] in keys) for axis in (0, 1)) if keys else None)
                minimum_displacement, maximum_displacement = \
                    self._motion_displacement_bounds(item, frame.shape)
                if (temporal_match and delta is not None and
                        minimum_displacement <= hypot(*delta) <=
                            maximum_displacement and
                        ((direction is not None and hypot(*direction)) or
                            mouse_target is not None)):
                    expected = direction
                    if expected is None:
                        previous_point = tuple(point - movement for point, movement in
                            zip(item.point, delta))
                        toward_target = tuple(target - point for target, point in
                            zip(mouse_target, previous_point))
                        target_distance = hypot(*toward_target)
                        expected = (tuple(value / target_distance for value in toward_target)
                            if target_distance > 1.0 else None)
                    if expected is not None and hypot(*expected) > 0:
                        alignment = sum(a * b for a, b in zip(delta, expected)) / (
                            hypot(*delta) * hypot(*expected))
                details = self._localization_candidate_payload(item, "motion",
                    candidate_id=item.component_id,
                    bbox_scale=1.0, displacement_scale=1.0)
                details.update({"component_id": item.component_id,
                    "observation_id": item.observation_id,
                    "source_observation_id": item.source_observation_id,
                    "reused_unchanged": item.reused_unchanged,
                    "tracking_votes": self.track_votes.get(item.component_id, 0.0),
                    "motion_votes": float(score), "motion_vote_directions": [list(row)
                        for row in sorted(history)], "action_alignment": alignment,
                    "temporal_correlation": (bool(temporal_match)
                        if action_interval is not None else None),
                    "temporal_correlation_checked": action_interval is not None})
                self._localization_candidate_details[
                    f"motion:{item.component_id}"] = details
            if diagnostics_started_at is not None:
                pipeline_profile["p04_diagnostic_payload_ms"] = (
                    pipeline_profile.get("p04_diagnostic_payload_ms", 0.0) +
                    (time.perf_counter() - diagnostics_started_at) * 1000.0)
        candidate = next((item for item in candidates if
            _component_id(item) == self.motion_id), None)
        result = None
        if candidate is not None:
            identity = _component_id(candidate)
            score, history = self.motion_votes.get(identity, (0.0, frozenset()))
            evidence = min(1.0, max(0.0, score) / 3.2) * min(
                1.0, len(history) / 2.0)
            confidence = .99 * evidence
            if confidence >= .55:
                result = replace(candidate, confidence=confidence,
                    displacement=(tuple(float(value) for value in candidate.displacement)
                        if candidate.displacement is not None else None),
                    bbox=(tuple(int(round(value)) for value in candidate.bbox)
                        if candidate.bbox is not None else None))
                self.motion_discovery_stage = 1
        stage_token = (observation_token, stage)
        # Action intervals reach this path only after confirmed dispatch. Stage
        # progression must not depend on current-stage candidates existing;
        # otherwise a wrong descriptor can permanently trap discovery at stage 1.
        confirmed_movement_observation = (action_interval is not None and
            (keys or mouse_target is not None))
        if result is not None:
            self.motion_stage_failure_count = 0
            self._last_motion_stage_failure_token = stage_token
        elif (stage < 4 and confirmed_movement_observation and
                self._last_motion_stage_failure_token != stage_token):
            self.motion_stage_failure_count += 1
            self._last_motion_stage_failure_token = stage_token
            if self.motion_stage_failure_count >= 3:
                self.motion_discovery_stage = stage + 1
                self.motion_stage_failure_count = 0
        self._motion_result_observation_token = observation_token
        self._motion_result_observation_value = result
        return result

    def _motion_player_for_observation(self, frame, keys, action_interval, *, hsv,
            component_cache, template_mask_cache, template_gray_cache, appearance_cache,
            operation_timings_ms=None, pipeline_profile=None, colours=COLOURS,
            shared_candidates=None, mouse_target=None, expansion_colours=(),
            discovery_stage=None, registered_colours=()):
        """Run motion detection with this observation's reusable image work."""
        self._motion_preprocess_context = {
            "frame": frame, "hsv": hsv,
            "component_cache": component_cache,
            "template_mask_cache": template_mask_cache,
            "template_gray_cache": template_gray_cache,
            "appearance_cache": appearance_cache,
            "colours": tuple(colours),
            "expansion_colours": tuple(expansion_colours),
            "shared_candidates": shared_candidates,
            "discovery_stage": int(discovery_stage if discovery_stage is not None
                else 1 if shared_candidates is not None else 2),
            "registered_colours": tuple(registered_colours),
            "pipeline_profile": pipeline_profile}
        try:
            mouse_kwargs = ({"mouse_target": mouse_target}
                if mouse_target is not None else {})
            if operation_timings_ms is None:
                return self._motion_player(frame, keys, action_interval,
                    **mouse_kwargs)
            return self._motion_player(frame, keys, action_interval,
                operation_timings_ms=operation_timings_ms,
                **mouse_kwargs)
        finally:
            self._motion_preprocess_context = None

    def _motion_detection_decision(self, descriptor_candidate, *,
            action_confirmed, keys, descriptor_action_alignment,
            reacquisition_pending, previous_localization_source=None,
            action_interval_available=False, action_motion_available=False):
        """Keep full discovery for uncertain identity or unverified movement."""
        action_motion_available = action_motion_available or bool(keys)
        if self.motion_discovery_stage > 1:
            if (action_confirmed and action_motion_available and
                    action_interval_available):
                return True, (f"progressive_motion_stage_{self.motion_discovery_stage}_"
                    f"after_{self.motion_stage_failure_count}_unresolved_actions")
            return False, "progressive_motion_waiting_for_confirmed_action"
        if reacquisition_pending:
            if (self.motion_id is None and not (action_confirmed and action_motion_available and
                    action_interval_available)):
                return False, "reacquisition_waiting_for_action_evidence"
            return True, "reacquisition"
        if descriptor_candidate is None:
            return True, "descriptor_missing_or_ambiguous"
        if previous_localization_source == "action_correlated":
            return True, "motion_identity_validation"
        if self.tracking_confidence < .90:
            return True, "tracking_uncertain"
        if action_confirmed and action_motion_available and descriptor_action_alignment < .45:
            return True, "action_evidence_validation"
        return False, ("descriptor_action_correlated" if action_confirmed and action_motion_available
            else "stable_descriptor_tracking")

    def _estimate_camera_motion(self, frame, *, profile=None, gray=None):
        """Run phase correlation only when the grayscale frame delta is widespread."""
        conversion_started_at = time.perf_counter() if profile is not None else None
        if gray is None:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        phase_gray = gray.astype(np.float32)
        if conversion_started_at is not None:
            profile["frame_conversion_ms"] = (time.perf_counter() -
                conversion_started_at) * 1000.0
        same_shape = (self.previous_gray is not None and
            self.previous_gray.shape == phase_gray.shape)
        changed_fraction = None
        if same_shape:
            changed_fraction = float(np.count_nonzero(cv2.absdiff(
                self.previous_gray, phase_gray) > CAMERA_MOTION_PIXEL_DELTA)) / max(
                    1, phase_gray.shape[0] * phase_gray.shape[1])
        run_phase = (same_shape and
            changed_fraction >= CAMERA_MOTION_CHANGED_FRACTION)
        phase_started_at = time.perf_counter() if profile is not None else None
        if run_phase:
            shift, response = cv2.phaseCorrelate(self.previous_gray, phase_gray)
            if np.all(np.isfinite(shift)) and np.isfinite(response):
                self.environment_displacement = (-float(shift[0]), -float(shift[1]))
                self.environment_motion_confidence = max(0.0, min(1.0, float(response)))
            else:
                self.environment_displacement = None
                self.environment_motion_confidence = 0.0
        else:
            self.environment_displacement = ((0.0, 0.0) if same_shape else None)
            self.environment_motion_confidence = (1.0 if same_shape else 0.0)
        if phase_started_at is not None:
            profile["phase_correlation_ms"] = (time.perf_counter() -
                phase_started_at) * 1000.0 if run_phase else 0.0
        if profile is not None:
            profile["frame_delta_changed_fraction"] = changed_fraction
            profile["phase_correlation_ran"] = bool(run_phase)
            profile["phase_correlation_skip_reason"] = (
                None if run_phase else "initial_or_resize" if not same_shape else
                "stable_camera_frame_delta")
        # Store exactly the float32 phase input for the next frame. No view of
        # the decoded frame is retained or mutated by phase correlation.
        self.previous_gray = phase_gray
        return gray

    def _semantic_target_view(self, row, obj, rows):
        class_id = row.get("class_id")
        if not class_id:
            return obj
        classes = {item["class_id"]: item for item in rows if item.get("class_id")}
        record = self.detector.component_memory.get(obj.component_id, {})
        associations = record.setdefault("semantics", {})
        resolved = [identifier for identifier in classes
            if associations.get(identifier, {}).get("verified") is True]
        if len(resolved) == 1:
            return replace(obj, semantic_class_id=class_id) if class_id == resolved[0] else None
        if len(classes) == 1:
            return replace(obj, semantic_class_id=class_id)
        if len({(item["behaviour"], item.get("action_name")) for item in classes.values()}) == 1:
            if class_id == min(classes):
                return replace(obj, semantic_alternatives=tuple(sorted(classes)))
        return None

    def _identity_descriptor(self, identity):
        key = identity[1]
        if not isinstance(key, str):
            return key
        return next((_descriptor(row["target"]) for row in
            (self.strategy or {}).get("guidance", ()) if row.get("class_id") == key), ())

    def perception_requirements_key(self):
        rows, localize = self._active_perception_requirements()
        return (localize, (self.strategy or {}).get("player") if localize else None,
            tuple((row["behaviour"], row.get("class_id"), _descriptor(row["target"]),
                row.get("priority"), row.get("action_name")) for row in rows))

    def _active_perception_requirements(self):
        """Derive visual work from the current stage and applicable guidance."""
        stage = self._active_behaviour_stage(evaluate_conditions=False)
        guidance = self.strategy.get("guidance", ()) if self.strategy else ()
        if stage is None:
            for row in guidance:
                binding = self._action_binding(row.get("action_name") or row["behaviour"])
                if (self._spatial_stage(row) and not binding.get("mouse_button") or
                        not (binding.get("key") or binding.get("mouse_button"))):
                    return guidance, True
            return guidance, False
        target = stage.get("target")
        rows = ([{**stage, "priority": stage.get("priority", 1.0)}] if target else [])
        conditions = [condition for field in ("start_conditions", "success_conditions",
            "interrupt_conditions") for condition in stage.get(field, ())]
        for condition in conditions:
            if condition.get("target") and condition["kind"] in {
                    "distance", "relative_position", "threat"}:
                rows.append({"behaviour": "condition", "target": condition["target"],
                    "priority": 0.0, "class_id": condition.get("class_id")})
        binding = self._action_binding(stage.get("action_name") or stage["behaviour"])
        requires_player = (self._spatial_stage(stage) or
            (stage["behaviour"] in {"attack", "interact"} and target and
                not (binding.get("key") or binding.get("mouse_button"))) or
            any(condition["kind"] in {"distance", "relative_position"}
                for condition in conditions))
        if conditions or (target and not self._spatial_stage(stage)):
            rows.extend(row for row in guidance
                if _descriptor(row["target"]) != _descriptor(target) and any(
                    self._action_binding(row.get("action_name") or row["behaviour"]).get(field)
                    for field in ("key", "mouse_button")))
        return rows, requires_player

    def observe(self, image, now, *, previous_step=None, previous_action_id=None,
                physical=None, observation_id=None, diagnostics=False,
                localization_eligible=True, relocalization_pass=False,
                operation_timings_ms=None, pipeline_profile=None,
                action_dispatch_confirmed=False, decoded_frame=None):
        def record_operation(field, started_at):
            if operation_timings_ms is not None and started_at is not None:
                operation_timings_ms[field] = operation_timings_ms.get(field, 0.0) + (
                    time.perf_counter() - started_at) * 1000.0

        tracking_identity_before = self.track_id
        previous_localization_source = self.localization_source
        reacquisition_pending_before = self.reacquisition_pending
        self._localization_diagnostics_enabled = bool(diagnostics)
        self._localization_candidate_details = {}
        self._localization_rejection_reason = None
        self._selected_localization_source = None
        self.last_localization_diagnostics = None
        p04_profile = (pipeline_profile.setdefault("p04", {})
            if pipeline_profile is not None else None)
        if p04_profile is not None:
            p04_profile.setdefault("motion_detection_ran", False)
            p04_profile.setdefault("motion_detection_reason", None)
        self.now = now
        self._predicted_target_cache.clear()
        self._spatial_pair_cache.clear()
        self._relative_position_cache.clear()
        self._expire_pending_achievement_confirmations(now)
        self.observation_id = str(observation_id) if observation_id is not None else None
        action_interval = None
        action_interval_recorded = False
        if previous_action_id is not None:
            action_key = str(previous_action_id)
            action_interval = self.action_intervals.get(action_key)
            action_interval_recorded = action_interval is not None
            if action_interval_recorded and physical in {
                    "completed", "failed", "cancelled", "unavailable", "not_dispatched"}:
                self.action_intervals.pop(action_key, None)
            if action_interval is None and previous_step:
                duration = max(.03, float(previous_step.get("duration_ms", 200)) / 1000.0)
                action_interval = (max(0.0, float(now) - duration), float(now))
        previous_target_ids = {_target_identity(kind, descriptor, obj)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= DESCRIPTOR_CONFIDENCE_MIN}
        previous_target_by_component = {}
        for kind, descriptor, objects, _priority in self.visible:
            for obj in objects:
                if obj.component_id is not None and obj.confidence >= DESCRIPTOR_CONFIDENCE_MIN:
                    previous_target_by_component[(kind, obj.semantic_class_id, int(obj.component_id))] = \
                        _target_identity(kind, descriptor, obj)
        last_player = self.player.point if self.player is not None else self.last_player_point
        if previous_action_id in self.unlocalized_action_ids:
            action_id = str(previous_action_id)
            if physical == "completed":
                self._record_action_outcome(action_id, "input_execution_confirmed")
                self._append_evidence({"behaviour": "execution",
                    "outcome": "input_execution_confirmed", "action_id": action_id})
                for identity in self.action_targets.get(action_id, ()):
                    self._store_achievement_confirmation(identity, action_id,
                        {"target_action_dispatched": True})
                self.unlocalized_action_ids.discard(action_id)
            elif physical in {"failed", "unavailable", "not_dispatched", "cancelled"}:
                index = self.behaviour_sequence_index
                direct_attempt = (index < len(self.behaviour_sequence_state) and
                    self.behaviour_sequence_state[index].get("direct") and
                    self.behaviour_sequence_state[index].get("last_action_id") == action_id)
                if physical != "not_dispatched" or direct_attempt:
                    self._record_action_outcome(action_id, "input_execution_failed",
                        measurement=True)
                    self._append_evidence({"behaviour": "execution",
                        "outcome": ("execution_unavailable" if physical == "unavailable"
                            else "execution_failed"), "action_id": action_id})
                self.unlocalized_action_ids.discard(action_id)
                self.action_targets.pop(action_id, None)
        self.player, self.visible = None, []
        self.localization_source = None
        if physical == "completed" and previous_step and previous_step.get("mouse_position"):
            self.cursor = tuple(previous_step["mouse_position"])
        if not image:
            if p04_profile is not None:
                p04_profile["motion_detection_reason"] = "missing_screenshot"
            if self._localization_diagnostics_enabled:
                self.last_localization_diagnostics = {
                    "source_observation_id": self.observation_id,
                    "source_timestamp_s": float(now),
                    "originating_action_id": previous_action_id,
                    "accepted": False, "rejection_reason": "missing_strategy_or_screenshot",
                    "decision_reason": "missing_strategy_or_screenshot",
                    "candidates": [], "selected_candidate": None,
                    "tracking_identity_reset_reason": self.tracking_identity_reset_reason}
                self.tracking_identity_reset_reason = None
            return None
        if decoded_frame is not None:
            guidance_rows, needs_player = self._active_perception_requirements()
            needs_player = localization_eligible and (needs_player or self.pending is not None)
            if not guidance_rows and not needs_player:
                self.previous_gray = self.environment_displacement = None
                self.environment_motion_confidence = 0.0
                if self.navigation_graph or self.blocked or self.movement_transitions:
                    self._reset_navigation()
                self.viewport = decoded_frame.rgb.size
                self.visible = []
                self._visible_objects_by_descriptor = {}
                self.last_detection_metrics = {"unique_descriptors": 0,
                    "detector_duration_ms": 0.0, "guidance_count": 0, "detected_instances": 0}
                if p04_profile is not None:
                    p04_profile["motion_detection_reason"] = "policy_does_not_require_localization"
                return None
            localization_eligible = needs_player
            frame = decoded_frame.bgr
        else:
            guidance_rows = (self.strategy or {}).get("guidance", ())
            decode_started_at = (time.perf_counter()
                if operation_timings_ms is not None else None)
            frame = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_COLOR)
            record_operation("screenshot_decode_ms", decode_started_at)
        if frame is None:
            if p04_profile is not None:
                p04_profile["motion_detection_reason"] = "screenshot_decode_failed"
            if self._localization_diagnostics_enabled:
                self.last_localization_diagnostics = {
                    "source_observation_id": self.observation_id,
                    "source_timestamp_s": float(now),
                    "originating_action_id": previous_action_id,
                    "accepted": False, "rejection_reason": "screenshot_decode_failed",
                    "decision_reason": "screenshot_decode_failed",
                    "candidates": [], "selected_candidate": None,
                    "tracking_identity_reset_reason": self.tracking_identity_reset_reason}
                self.tracking_identity_reset_reason = None
            return None
        self.candidate_frame = frame
        height, width = frame.shape[:2]
        self.viewport = width, height
        context = self._current_perception_context or {}
        camera_required = (decoded_frame is None or localization_eligible or
            any(row["target"]["colour"] == "gray" for row in guidance_rows))
        if (context.get("frame") is not frame or context.get("token") !=
                (self.observation_id, now)):
            camera_started_at = (time.perf_counter()
                if operation_timings_ms is not None else None)
            gray = np.asarray(decoded_frame.gray) if decoded_frame is not None else None
            if camera_required:
                p02_profile = (pipeline_profile.setdefault("p02", {})
                    if pipeline_profile is not None else None)
                gray = self._estimate_camera_motion(frame, profile=p02_profile, gray=gray)
                self.detector.camera_displacement = self.environment_displacement
                record_operation("camera_motion_ms", camera_started_at)
            else:
                self.previous_gray = self.environment_displacement = None
                self.environment_motion_confidence = 0.0
                self.detector.camera_displacement = None
            descriptor_started_at = (time.perf_counter()
                if operation_timings_ms is not None else None)
            hsv = (decoded_frame.hsv if decoded_frame is not None else
                cv2.cvtColor(frame, cv2.COLOR_BGR2HSV))
            context = {"frame": frame, "hsv": hsv, "token": (self.observation_id, now),
                "component_cache": {}, "template_mask_cache": {}, "detections": {},
                "template_gray_cache": {id(frame): gray}, "appearance_cache": {},
                "camera_processed": camera_required}
            self._current_perception_context = context
            record_operation("descriptor_detection_ms", descriptor_started_at)
        if camera_required and not context["camera_processed"]:
            camera_started_at = time.perf_counter() if operation_timings_ms is not None else None
            self._estimate_camera_motion(frame, gray=context["template_gray_cache"][id(frame)])
            self.detector.camera_displacement = self.environment_displacement
            context["camera_processed"] = True
            record_operation("camera_motion_ms", camera_started_at)
        if not self._navigation_coordinates_stable() and (
                self.navigation_graph or self.blocked or self.movement_transitions):
            self._reset_navigation()
        hsv = context["hsv"]
        component_cache = context["component_cache"]
        template_mask_cache = context["template_mask_cache"]
        template_gray_cache = context["template_gray_cache"]
        appearance_cache = context["appearance_cache"]
        if self.strategy is None:
            localization_started_at = (time.perf_counter()
                if operation_timings_ms is not None else None)
            motion_action_confirmed = bool(localization_eligible and previous_action_id and
                ((action_interval_recorded and physical in {"running", "completed"}) or
                    action_dispatch_confirmed) and
                previous_step and
                action_interval is not None)
            keys = self.movement_keys(previous_step or {}) if motion_action_confirmed else ()
            mouse_target = (self._mouse_movement_target(previous_step)
                if motion_action_confirmed else None)
            if reacquisition_pending_before:
                run_motion, motion_run_reason = self._motion_detection_decision(
                    None, action_confirmed=motion_action_confirmed, keys=keys,
                    descriptor_action_alignment=0.0,
                    reacquisition_pending=True,
                    action_interval_available=action_interval is not None,
                    action_motion_available=bool(keys or mouse_target))
            elif motion_action_confirmed and (keys or mouse_target) and action_interval is not None:
                run_motion, motion_run_reason = True, "initial_action_correlated_motion"
            elif not self.motion_baseline_observed:
                run_motion, motion_run_reason = True, "initial_localization_baseline"
            else:
                run_motion, motion_run_reason = False, "awaiting_confirmed_action_evidence"
            motion_started_at = (time.perf_counter()
                if run_motion and (operation_timings_ms is not None or
                    pipeline_profile is not None) else None)
            motion_player = (self._motion_player_for_observation(frame, keys,
                action_interval if motion_action_confirmed else None,
                hsv=hsv, component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                template_gray_cache=template_gray_cache,
                appearance_cache=appearance_cache,
                pipeline_profile=pipeline_profile,
                mouse_target=mouse_target,
                **({"operation_timings_ms": operation_timings_ms}
                    if operation_timings_ms is not None else {})) if run_motion else None)
            if run_motion:
                self.motion_baseline_observed = True
            record_operation("motion_detection_ms", motion_started_at)
            if pipeline_profile is not None:
                p04_profile = pipeline_profile.setdefault("p04", {})
                component_calls = pipeline_profile.get("shared_component_calls", ())
                registry_reused = any(row.get("registry_reused")
                    for row in component_calls if isinstance(row, dict))
                discovered_missing = any(not row.get("registry_reused")
                    for row in component_calls if isinstance(row, dict))
                motion_source = ("shared_registry_plus_missing_colour_discovery"
                    if registry_reused and discovered_missing else
                    "shared_component_registry" if registry_reused else
                    "additional_colour_discovery")
                p04_profile["motion_detection_ms"] = p04_profile.get(
                    "motion_detection_ms", 0.0) + ((time.perf_counter() -
                        motion_started_at) * 1000.0 if motion_started_at is not None else 0.0)
                p04_profile.update({
                    "motion_detection_ran": bool(run_motion),
                    "motion_detection_reason": motion_run_reason,
                    "descriptor_localization_succeeded": False,
                    "motion_candidate_found": motion_player is not None,
                    "motion_changed_localization": motion_player is not None,
                    "motion_confirmed_existing_identity": False,
                    "motion_action_correlated_evidence": bool(motion_action_confirmed and
                        motion_player is not None and motion_player.displacement is not None),
                    "reacquisition_pending_before": reacquisition_pending_before,
                    "reacquisition_pending_after": self.reacquisition_pending,
                    "reacquisition_triggered": (not reacquisition_pending_before and
                        self.reacquisition_pending),
                    "reacquisition_completed": (reacquisition_pending_before and
                        not self.reacquisition_pending and motion_player is not None)})
            if motion_player is not None:
                self.player = motion_player
                self.last_player_point = motion_player.point
                self.localization_source = "action_correlated"
                self._selected_localization_source = "motion"
            if self._localization_diagnostics_enabled:
                candidates = list(self._localization_candidate_details.values())
                selected = (None if motion_player is None else {
                    "candidate_source": "motion",
                    "candidate_id": _component_id(motion_player)})
                for row in candidates:
                    row["selected"] = bool(selected and
                        row.get("candidate_source") == selected["candidate_source"] and
                        row.get("candidate_id") == selected["candidate_id"])
                self.last_localization_diagnostics = {
                    "source_observation_id": self.observation_id,
                    "source_timestamp_s": float(now),
                    "originating_action_id": previous_action_id,
                    "active_player_descriptor": None, "player_mode": "unknown",
                    "candidates": candidates, "selected_candidate": selected,
                    "accepted": motion_player is not None,
                    "rejection_reason": (None if motion_player is not None else
                        "missing_strategy" if not self.bootstrap_movement_bindings else
                        "no_confirmed_action_displacement"),
                    "decision_reason": ("accepted_action_correlated_motion"
                        if motion_player is not None else "initial_exploration_no_match"),
                    "tracking_identity_before": tracking_identity_before,
                    "tracking_identity_reset_reason": self.tracking_identity_reset_reason,
                    "localization_source": self.localization_source}
                self.tracking_identity_reset_reason = None
            record_operation("player_localization_ms", localization_started_at)
            return None
        player = self.strategy["player"]
        player_descriptor = (_descriptor(player.get("identity") or {})
            if isinstance(player.get("identity"), dict) else None)
        if self._motion_discovery_descriptor != player_descriptor:
            self.motion_discovery_stage = 1
            self.motion_stage_failure_count = 0
            self._last_motion_stage_failure_token = None
            self._motion_discovery_descriptor = player_descriptor
            self._motion_result_observation_token = None
            self._motion_result_observation_value = None
        detections = context["detections"]
        appearance_required = set()
        if decoded_frame is None or localization_eligible:
            appearance_required.update(_descriptor(row["target"]) for row in guidance_rows)
            if player_descriptor is not None:
                appearance_required.add(player_descriptor)
        classes_by_descriptor = {}
        for row in self.strategy.get("guidance", ()):
            if row.get("class_id"):
                classes_by_descriptor.setdefault(_descriptor(row["target"]), set()).add(row["class_id"])
        appearance_required.update(descriptor for descriptor, classes in classes_by_descriptor.items()
            if len(classes) > 1)
        detector_duration_ms = 0.0
        detector_timing_kwargs = (
            {"operation_timings_ms": operation_timings_ms}
            if operation_timings_ms is not None else {})

        def detect(descriptor):
            nonlocal detector_duration_ms
            identity = _descriptor(descriptor)
            need_appearance = identity in appearance_required
            appearance_ready = context.setdefault("detection_appearance_ready", set())
            if identity not in detections or need_appearance and identity not in appearance_ready:
                detection_started_at = time.perf_counter()
                detect_kwargs = {"now": now, "observation_id": self.observation_id,
                    "component_cache": component_cache,
                    "template_mask_cache": template_mask_cache,
                    "template_gray_cache": template_gray_cache,
                    "appearance_cache": appearance_cache,
                    **detector_timing_kwargs}
                if not need_appearance:
                    detect_kwargs["include_appearance_signature"] = False
                if pipeline_profile is not None:
                    detect_kwargs.update(pipeline_profile=pipeline_profile,
                        profile_stage="p03")
                detections[identity] = self.detector.detect(frame, identity, hsv=hsv,
                    **detect_kwargs)
                if need_appearance:
                    appearance_ready.add(identity)
                detector_duration_ms += (time.perf_counter() - detection_started_at) * 1000
                record_operation("descriptor_detection_ms", detection_started_at)
            return detections[identity]

        # Establish the shared physical-component view before applying any
        # player/object-specific descriptor filters. The raw colour component
        # extraction is cached for this decoded observation, so each later
        # descriptor call reuses the same component sets and the registry IDs.
        required_colours = []

        def require_colour(value):
            if (isinstance(value, (tuple, list)) and len(value) == 3 and
                    value[0] in COLOURS and value[0] not in required_colours):
                required_colours.append(value[0])

        player_definition = self.strategy.get("player", {})
        if (localization_eligible and isinstance(player_definition, dict) and
                player_definition.get("mode") == "visual"):
            require_colour(_descriptor(player_definition["identity"])
                if isinstance(player_definition.get("identity"), dict) else None)
        for guidance in guidance_rows:
            if isinstance(guidance, dict):
                require_colour(_descriptor(guidance["target"])
                    if isinstance(guidance.get("target"), dict) else None)
        prepopulate_colours = tuple(required_colours)
        if prepopulate_colours and decoded_frame is None:
            registry_started_at = time.perf_counter()
            self.detector.observe_components(frame, hsv=hsv, now=now,
                observation_id=self.observation_id, colours=prepopulate_colours,
                operation_timings_ms=operation_timings_ms,
                component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                appearance_cache=appearance_cache,
                template_gray_cache=template_gray_cache,
                pipeline_profile=pipeline_profile, profile_stage="p03",
                track=False,
                max_width=width)
            self.environment_regions = tuple(self.detector.environment_regions.values())
            detector_duration_ms += (time.perf_counter() - registry_started_at) * 1000.0
            record_operation("descriptor_detection_ms", registry_started_at)

        localization_started_at = (time.perf_counter()
            if operation_timings_ms is not None else None)
        if localization_eligible and (player["mode"] == "visual" or
                decoded_frame is not None and player["mode"] == "unknown"):
            pending_matches = (self.pending is None or self.pending.action_id is None or
                previous_action_id == self.pending.action_id)
            action_confirmed = (bool(previous_action_id) and pending_matches and
                physical == "completed")
            motion_action_confirmed = (action_confirmed or bool(
                previous_action_id and pending_matches and previous_step and
                action_interval is not None and
                ((physical == "running" and action_interval_recorded) or
                    action_dispatch_confirmed)))
            keys = self.movement_keys(previous_step or {}) if motion_action_confirmed else ()
            mouse_target = (self._mouse_movement_target(previous_step)
                if motion_action_confirmed else None)
            player_kwargs = ({"mouse_target": mouse_target}
                if mouse_target is not None else {})
            candidate = (self._player(detect(player["identity"]), keys,
                action_interval if motion_action_confirmed else None,
                frame_shape=frame.shape, **player_kwargs) if player_descriptor else None)
            descriptor_candidate = candidate
            descriptor_action_alignment = self.last_descriptor_action_alignment
            run_motion, motion_reason = self._motion_detection_decision(
                descriptor_candidate, action_confirmed=motion_action_confirmed, keys=keys,
                descriptor_action_alignment=descriptor_action_alignment,
                reacquisition_pending=reacquisition_pending_before,
                previous_localization_source=previous_localization_source,
                action_interval_available=action_interval is not None,
                action_motion_available=bool(keys or mouse_target))
            if (decoded_frame is not None and candidate is not None and
                    candidate.confidence >= DESCRIPTOR_CONFIDENCE_MIN and
                    not reacquisition_pending_before and self.tracking_confidence >= .90):
                run_motion, motion_reason = False, "stable_descriptor_tracking"
            motion_started_at = (time.perf_counter()
                if run_motion and (operation_timings_ms is not None or
                    pipeline_profile is not None) else None)
            motion_colours = ((player_descriptor[0],) if player_descriptor is not None
                else COLOURS)
            shared_motion_candidates = (detections.get(player_descriptor)
                if player_descriptor is not None else None)
            if not shared_motion_candidates:
                shared_motion_candidates = None
            current_registry_token = (float(now), self.observation_id)
            registered_colours = tuple(colour for colour, token in
                self.detector._component_registry_observation_by_colour.items()
                if isinstance(token, tuple) and token and
                    token[0] == current_registry_token and
                    colour not in motion_colours)
            motion_player = (self._motion_player_for_observation(frame, keys,
                action_interval if motion_action_confirmed else None,
                hsv=hsv, component_cache=component_cache,
                template_mask_cache=template_mask_cache,
                template_gray_cache=template_gray_cache,
                appearance_cache=appearance_cache,
                pipeline_profile=pipeline_profile,
                colours=motion_colours,
                discovery_stage=self.motion_discovery_stage,
                registered_colours=registered_colours,
                expansion_colours=tuple(colour for colour in COLOURS
                    if colour not in motion_colours),
                shared_candidates=shared_motion_candidates,
                **({"mouse_target": mouse_target} if mouse_target is not None else {}),
                **({"operation_timings_ms": operation_timings_ms}
                    if operation_timings_ms is not None else {})) if run_motion else None)
            record_operation("motion_detection_ms", motion_started_at)
            motion_agrees = bool(motion_player is not None and
                descriptor_candidate is not None and
                dist(motion_player.point, descriptor_candidate.point) <= max(13.0,
                    .5 * (motion_player.size + descriptor_candidate.size)))
            if pipeline_profile is not None:
                p04_profile = pipeline_profile.setdefault("p04", {})
                component_calls = pipeline_profile.get("shared_component_calls", ())
                registry_reused = any(row.get("registry_reused")
                    for row in component_calls if isinstance(row, dict))
                discovered_missing = any(not row.get("registry_reused")
                    for row in component_calls if isinstance(row, dict))
                motion_source = ("shared_descriptor_candidates"
                    if shared_motion_candidates is not None else
                    "shared_registry_plus_missing_colour_discovery"
                    if registry_reused and discovered_missing else
                    "shared_component_registry" if registry_reused else
                    "additional_colour_discovery")
                p04_profile["motion_detection_ms"] = p04_profile.get(
                    "motion_detection_ms", 0.0) + ((time.perf_counter() -
                        motion_started_at) * 1000.0 if motion_started_at is not None else 0.0)
                motion_vote = (self.motion_votes.get(motion_player.component_id,
                    (0.0, frozenset()))[0]
                    if motion_player is not None else 0.0)
                p04_profile.update({
                    "motion_detection_ran": bool(run_motion),
                    "motion_detection_reason": motion_reason,
                    "motion_candidate_source": motion_source,
                    "descriptor_localization_succeeded": descriptor_candidate is not None,
                    "motion_candidate_found": motion_player is not None,
                    "motion_changed_localization": False,
                    "motion_confirmed_existing_identity": motion_agrees,
                    "motion_action_correlated_evidence": bool(motion_action_confirmed and
                        action_interval is not None and motion_player is not None and
                        motion_vote > 0.0 and self._displacement_matches_interval(
                            motion_player, action_interval)),
                    "reacquisition_pending_before": reacquisition_pending_before})
            action_correlated_descriptor = (candidate is not None and
                descriptor_action_alignment >= .45)
            descriptor_evidence = (self.track_votes.get(candidate.component_id, 0.0)
                if candidate is not None else 0.0)
            descriptor_action_confidence = .65 + .34 * min(1.0,
                max(0.0, descriptor_evidence) / 3.2)
            if motion_player is not None and not self.last_descriptor_continuity_confirmed and (
                    candidate is None or
                    not action_correlated_descriptor or
                    motion_player.confidence >= descriptor_action_confidence):
                candidate = motion_player
                motion_selected = True
            else:
                motion_selected = False
            if pipeline_profile is not None:
                pipeline_profile["p04"]["motion_changed_localization"] = bool(
                    motion_selected and (descriptor_candidate is None or not motion_agrees))
            movement_validated = False
            if (candidate is not None and motion_action_confirmed and (keys or mouse_target)
                    and action_interval is not None
                    and self._displacement_matches_interval(candidate, action_interval)):
                measured = candidate.displacement
                measured_distance = hypot(*measured) if measured is not None else 0.0
                if measured_distance < 2:
                    # A stable player with no displacement indicates a blocked
                    # move, not a bad identity match.
                    pass
                else:
                    if keys:
                        expected = self._expected_direction(keys)
                        alignment = _movement_alignment(measured, expected,
                            candidate.confidence * (max(self.tracking_confidence, .75)
                                if self.reacquisition_pending else self.tracking_confidence))
                    else:
                        alignment = descriptor_action_alignment >= .45
                    if alignment:
                        movement_validated = True
                        self.tracking_confidence = min(1.0, self.tracking_confidence + .1)
                        self.inconsistent_actions = 0
                    elif self.last_descriptor_continuity_confirmed:
                        self.inconsistent_actions = 0
                    else:
                        self.tracking_confidence *= .65
                        self.inconsistent_actions += 1
                        if self.inconsistent_actions >= 3:
                            self.track_id = None
                            self.track_component_id = None
                            self.track_votes.clear()
                            if self._localization_diagnostics_enabled:
                                self.tracking_identity_reset_reason = \
                                    "repeated_inconsistent_action_displacement"
                            if motion_selected and candidate.detector_provenance is not None:
                                rejected_motion_id = candidate.component_id
                                self.motion_votes.pop(rejected_motion_id, None)
                                if self.motion_id == rejected_motion_id:
                                    self.motion_id = None
                            motion_player = None
                            self.reacquisition_pending = True
                            candidate = None
            if candidate is not None:
                if self.reacquisition_pending:
                    reacquired = (movement_validated or motion_selected or
                        action_correlated_descriptor or
                        self.last_descriptor_continuity_confirmed)
                    if not reacquired:
                        candidate = None
                if candidate is not None and self.reacquisition_pending:
                    self.tracking_confidence = max(.70, self.tracking_confidence)
                    self.inconsistent_actions = 0
                    self.reacquisition_pending = False
                if candidate is not None and motion_selected:
                    self.player = candidate
                    self.localization_source = "action_correlated"
                    self._selected_localization_source = "motion"
                elif candidate is not None:
                    confidence = candidate.confidence * self.tracking_confidence
                    self.player = replace(candidate, confidence=confidence)
                    self.localization_source = ("visual_descriptor+action_correlated"
                        if movement_validated or action_correlated_descriptor else
                        "visual_descriptor")
                    self._selected_localization_source = "descriptor"
            else:
                if motion_player is not None and motion_player.confidence >= .55:
                    self.inconsistent_actions = 0
                    self.reacquisition_pending = False
                    self.player = motion_player
                    self.localization_source = "action_correlated"
                    self._selected_localization_source = "motion"
            if self.player is None and self._localization_rejection_reason is None:
                candidate_sources = {row.get("candidate_source")
                    for row in self._localization_candidate_details.values()}
                self._localization_rejection_reason = (
                    "reacquisition_not_confirmed" if self.reacquisition_pending else
                    "repeated_inconsistent_action_displacement"
                        if self.tracking_identity_reset_reason ==
                            "repeated_inconsistent_action_displacement" else
                    "descriptor_candidates_not_disambiguated"
                        if detections.get(player_descriptor) or "descriptor" in candidate_sources else
                    "motion_candidates_below_confidence_threshold"
                        if "motion" in candidate_sources else "no_visual_candidates")
            if pipeline_profile is not None:
                pipeline_profile["p04"].update({
                    "motion_changed_localization": bool(
                        self._selected_localization_source == "motion" and
                        (descriptor_candidate is None or not motion_agrees)),
                    "reacquisition_pending_after": self.reacquisition_pending,
                    "reacquisition_triggered": (not reacquisition_pending_before and
                        self.reacquisition_pending),
                    "reacquisition_completed": (reacquisition_pending_before and
                        not self.reacquisition_pending and self.player is not None)})
        elif localization_eligible:
            anchor = self.cursor if player["mode"] == "cursor" else player["anchor"]
            if anchor is not None:
                self.player = Object(0, (anchor[0] * width, anchor[1] * height), 0, .95, None)
                self.localization_source = player["mode"]
                self._selected_localization_source = player["mode"]
            else:
                self._localization_rejection_reason = "missing_localization_anchor"
        else:
            self._localization_rejection_reason = "lifecycle_not_active"
        if p04_profile is not None and p04_profile.get("motion_detection_reason") is None:
            p04_profile["motion_detection_ran"] = False
            p04_profile["motion_detection_reason"] = (
                "lifecycle_ineligible" if not localization_eligible else
                "non_visual_localization_mode" if self.strategy is not None and
                    self.strategy.get("player", {}).get("mode") != "visual" else
                "localization_not_attempted")
        if self.player is not None:
            self.last_player_point = self.player.point
        if (self.player is not None and self.player.confidence >= DESCRIPTOR_CONFIDENCE_MIN
                and self.navigation_graph_active
                and localization_eligible and self._navigation_coordinates_stable()):
            self._remember_position(self.player.point)
        record_operation("player_localization_ms", localization_started_at)
        grouped_targets = []
        self.perception_counts = {}
        if self.player is not None and self.player.detector_provenance is not None:
            player_descriptor = self.player.detector_provenance
        semantic_matches = {}
        semantic_rows = (self.strategy or {}).get("guidance", ())
        active_descriptors = {_descriptor(row["target"]) for row in guidance_rows}
        for row in semantic_rows:
            descriptor = _descriptor(row["target"])
            if row.get("class_id") and descriptor in active_descriptors:
                for obj in detect(row["target"]):
                    semantic_matches.setdefault(_component_id(obj), []).append(row)
        for component_id, rows in semantic_matches.items():
            record = self.detector.component_memory.get(component_id)
            if record is not None:
                record["applicable_semantic_classes"] = tuple(sorted(
                    {row["class_id"] for row in rows}))
        for row in guidance_rows:
            targets = []
            raw_targets = detect(row["target"])
            identity = _descriptor(row["target"])
            count_key = row["behaviour"], identity
            counts = self.perception_counts.setdefault(count_key,
                {"raw_detector_match_count": 0, "actionable_instance_count": 0})
            counts["raw_detector_match_count"] = len(raw_targets)
            if row.get("class_id"):
                counts.setdefault("classes", {})[row["class_id"]] = {
                    "raw_detector_match_count": len(raw_targets), "actionable_instance_count": 0}
            for obj in raw_targets:
                if row.get("class_id"):
                    obj = self._semantic_target_view(row, obj,
                        semantic_matches.get(_component_id(obj), (row,)))
                    if obj is None:
                        continue
                elif row["behaviour"] != "condition" and semantic_matches.get(_component_id(obj)):
                    matching = [entry for entry in semantic_matches[_component_id(obj)]
                        if entry["behaviour"] == row["behaviour"] and
                            _descriptor(entry["target"]) == identity]
                    if matching:
                        obj = self._semantic_target_view(matching[0], obj,
                            semantic_matches[_component_id(obj)])
                        if obj is None:
                            continue
                    elif len({entry["class_id"] for entry in semantic_matches[_component_id(obj)]}) > 1:
                        continue
                component_record = self.detector.component_memory.get(
                    obj.component_id, {})
                semantic = component_record.get("semantics", {})
                latest_semantic = semantic.get(obj.semantic_class_id or identity)
                if (latest_semantic is None and not obj.semantic_class_id and
                        not obj.semantic_alternatives and len(semantic) == 1):
                    latest_semantic = next(iter(semantic.values()))
                latest_semantic = latest_semantic or {}
                if latest_semantic or row.get("action_name") is not None:
                    obj = replace(obj, object_type=latest_semantic.get("object_type"),
                        gameplay_role=latest_semantic.get("gameplay_role"),
                        semantic_behaviour=latest_semantic.get("behaviour"),
                        semantic_priority=latest_semantic.get("priority"),
                        semantic_action=(latest_semantic.get("action_name") or
                            row.get("action_name")))
                if self.player is not None and self._same_tracked_component(
                        self.player, obj, player_descriptor,
                        _descriptor(row["target"])):
                    continue
                targets.append(obj)
            if targets:
                grouped_targets.append((row["behaviour"], _descriptor(row["target"]),
                    targets, row["priority"]))
        deduplication_started_at = (time.perf_counter()
            if operation_timings_ms is not None else None)
        self.visible = self._deduplicate_visible_targets(
            [row for row in grouped_targets if row[0] != "condition"])
        objects_by_descriptor = {}
        for _, descriptor, objects, _ in grouped_targets:
            bucket = objects_by_descriptor.setdefault(descriptor, {})
            for obj in objects:
                bucket.setdefault((_component_id(obj), obj.semantic_class_id), obj)
        self._visible_objects_by_descriptor = {
            descriptor: list(objects.values()) for descriptor, objects in objects_by_descriptor.items()}
        self.environment_regions = tuple(self.detector.environment_regions.values())
        record_operation("object_deduplication_ms", deduplication_started_at)
        current_target_by_component = {}
        current_target_objects = {}
        for kind, descriptor, objects, _priority in self.visible:
            for obj in objects:
                if obj.component_id is not None and obj.confidence >= DESCRIPTOR_CONFIDENCE_MIN:
                    key = kind, obj.semantic_class_id, int(obj.component_id)
                    current_target_by_component[key] = _target_identity(
                        kind, descriptor, obj)
                    current_target_objects[key] = obj
        for physical_identity, current_identity in current_target_by_component.items():
            kind, _, component_id = physical_identity
            self._reassociate_component_target_state(kind, component_id,
                current_identity)
            previous_identity = previous_target_by_component.get(physical_identity)
            if previous_identity is not None and previous_identity != current_identity:
                previous_target_ids.discard(previous_identity)
                previous_target_ids.add(current_identity)
            if self.selected_target == current_identity:
                selected_obj = current_target_objects[physical_identity]
                self.selected_target_point = selected_obj.point
                self.selected_target_size = selected_obj.size
        self.last_detection_metrics = {
            "unique_descriptors": len(detections),
            "detector_duration_ms": round(detector_duration_ms, 3),
            "guidance_count": len(self.strategy.get("guidance", ())),
            "detected_instances": sum(len(items) for items in detections.values()),
        }
        for kind, descriptor, objects, _priority in self.visible:
            counts = self.perception_counts.setdefault((kind, descriptor),
                {"raw_detector_match_count": 0, "actionable_instance_count": 0})
            counts["actionable_instance_count"] = len(objects)
            classes = counts.get("classes", {})
            for obj in objects:
                if obj.semantic_class_id in classes:
                    classes[obj.semantic_class_id]["actionable_instance_count"] += 1
        visible_target_ids = {_target_identity(kind, descriptor, obj)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= DESCRIPTOR_CONFIDENCE_MIN}
        reliable_visible_target_ids = {_target_identity(kind, descriptor, obj)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= .8}
        tracked_target_ids = (previous_target_ids | set(self.target_misses) | set(self.resolved_targets) |
            set(self.target_failures) | set(self.target_progress))
        if self.selected_target is not None:
            tracked_target_ids.add(self.selected_target)
        for identity in tracked_target_ids:
            if identity in visible_target_ids:
                self.target_misses.pop(identity, None)
                if identity in reliable_visible_target_ids:
                    pending = self.pending_achievement_confirmations.get(identity)
                    if pending is not None and not any(row.get("target_action_dispatched")
                            for row in pending.values()):
                        # A reliable reappearance disproves an unconfirmed
                        # disappearance or resource-only attribution.
                        pending.clear()
                        self.pending_achievement_confirmations.pop(identity, None)
                continue
            kind, descriptor, object_id = identity
            for action_id, identities in self.action_targets.items():
                if identity in identities:
                    pending = self.pending_achievement_confirmations.get(identity, {}).get(
                        action_id)
                    if pending and pending.get("target_action_dispatched"):
                        pending["target_disappeared_near"] = True
                        pending["disappeared_at_s"] = float(now)
            if self.detector.has_component(object_id):
                self.target_misses.pop(identity, None)
                continue
            misses = self.target_misses.get(identity, 0) + 1
            if misses >= 1:
                self.target_misses.pop(identity, None)
                self.resolved_targets.discard(identity)
                self.resolved_target_points.pop(identity, None)
                self.target_progress.pop(identity, None)
                self.target_failures.pop(identity, None)
                self.target_failure_positions.pop(identity, None)
                # Keep pending achievements and action associations past detector
                # expiry: indicator measurements may arrive after the track is gone.
                pending_for_target = self.pending_achievement_confirmations.get(identity, {})
                if not any(row.get("target_action_dispatched")
                        for row in pending_for_target.values()):
                    self.pending_achievement_confirmations.pop(identity, None)
                if self.selected_target == identity:
                    self.selected_target = None
                    self.selected_target_point = None
                    self.selected_target_size = 0.0
            else:
                self.target_misses[identity] = misses
        for identity in tuple(self.resolved_targets):
            if identity in visible_target_ids:
                self.target_misses.pop(identity, None)
        self.targets()
        if self._localization_diagnostics_enabled:
            selected_candidate = None
            if self.player is not None:
                selected_candidate = {"candidate_source": self._selected_localization_source,
                    "candidate_id": _component_id(self.player)}
            candidates = list(self._localization_candidate_details.values())
            for candidate_row in candidates:
                candidate_row["selected"] = bool(selected_candidate and
                    candidate_row.get("candidate_source") ==
                        selected_candidate.get("candidate_source") and
                    candidate_row.get("candidate_id") == selected_candidate.get("candidate_id"))
                candidate_row["rejection_reason"] = (None if candidate_row["selected"] else
                    self._localization_rejection_reason)
            self.last_localization_diagnostics = {
                "source_observation_id": self.observation_id,
                "source_timestamp_s": float(now),
                "originating_action_id": (str(previous_action_id)
                    if previous_action_id is not None else None),
                "active_player_descriptor": dict(player.get("identity") or {})
                    if isinstance(player.get("identity"), dict) else None,
                "player_mode": player.get("mode"),
                "candidates": candidates,
                "selected_candidate": selected_candidate,
                "accepted": self.player is not None,
                "rejection_reason": (None if self.player is not None else
                    self._localization_rejection_reason or "no_candidate_selected"),
                "decision_reason": (f"accepted_{self.localization_source}"
                    if self.player is not None else
                    self._localization_rejection_reason or "no_candidate_selected"),
                "tracking_identity_before": tracking_identity_before,
                "tracking_identity_reset_reason": self.tracking_identity_reset_reason,
                "tracking_confidence": float(self.tracking_confidence),
                "reacquisition_pending": bool(self.reacquisition_pending),
                "localization_source": self.localization_source,
            }
            self.tracking_identity_reset_reason = None
        return (None if relocalization_pass else
            self._feedback(physical, previous_action_id))

    def _feedback(self, physical, action_id=None):
        move = self.pending
        if not move:
            return None
        if move.action_id is not None and action_id != move.action_id:
            return None
        if physical in {"failed", "mismatch", "interrupted", "error", "timeout"}:
            self.pending = None
            self._record_action_outcome(move.action_id, "input_execution_failed",
                measurement=True)
            result = {"outcome": "execution_failed", "action_id": move.action_id,
                    "input_execution_confirmed": False,
                    "visual_effect_observed": False, "achievement_confirmed": False,
                    "effect_inconclusive": False, "gameplay_failure_confirmed": False,
                    "guided_behaviours": move.strategies, "outcomes": []}
            self._append_evidence(result)
            return result
        if physical == "completed" and move.confirmed_at is None:
            move.confirmed_at = self.now
            self._record_action_outcome(move.action_id, "input_execution_confirmed")
            observed_duration = max(.03, self.now - move.started)
            self.action_duration_estimate = .8 * self.action_duration_estimate + \
                .2 * min(2.0, observed_duration)
        if move.confirmed_at is None:
            if physical == "unavailable" and self.now - move.started >= 1.5:
                self.pending = None
                result = {"outcome": "execution_unavailable", "action_id": move.action_id,
                    "guided_behaviours": move.strategies, "outcomes": []}
                self._append_evidence(result)
                return result
            return None
        self.last_action_outcome = "input_execution_confirmed"
        expired = self.now - move.confirmed_at >= .75
        if self.player is None:
            if expired:
                self.pending = None
                self._record_action_outcome(move.action_id, "input_execution_confirmed")
                result = {"action_id": move.action_id,
                    "input_execution_completed": True,
                    "input_execution_confirmed": True,
                    "movement_confirmed": False,
                    "visual_effect_observed": False, "achievement_confirmed": False,
                    "effect_inconclusive": False, "gameplay_failure_confirmed": False,
                    "movement_status": "unreliable_localization",
                    "outcomes": [], "guided_behaviours": move.strategies}
                self._append_evidence(result)
                return result
            return None
        point = self.player.point
        fixed_localization = self.strategy["player"]["mode"] == "fixed"
        displacement = (self.environment_displacement if fixed_localization and
            self.environment_displacement is not None else
            tuple(b - a for a, b in zip(move.origin, point)))
        expected = self._expected_direction(move.keys)
        movement_attempted = bool(move.keys) and hypot(*expected) > 0
        confidence = min(move.confidence, self.player.confidence)
        aligned = _movement_alignment(displacement, expected, confidence)
        same_component = (move.player_component_id is not None and
            self.player.component_id is not None and
            self.detector._resolve_component_alias(move.player_component_id) ==
                self.detector._resolve_component_alias(self.player.component_id))
        significant = hypot(*displacement) >= 2
        localization_reliable = (confidence >= DESCRIPTOR_CONFIDENCE_MIN and
            (self.environment_motion_confidence >= .08 if fixed_localization else
                same_component or (move.player_component_id is None and
                    (aligned or not significant))))
        if localization_reliable and movement_attempted and significant:
            move.validated_displacement = displacement
            move.moved = True
            move.unexpected_movement = not aligned
        movement_confirmed = move.moved and localization_reliable
        move.stable = move.stable + 1 if dist(point, move.last_point) < 1.5 else 0
        move.last_point = point
        continuous = self.strategy["controls"]["motion"] == "continuous"
        needs_settle = bool(move.keys) and self.strategy["player"]["mode"] == "visual"
        if needs_settle and not continuous and not expired and not (move.moved and move.stable >= 2):
            return None
        self.pending = None
        blocked = movement_attempted and not move.moved and localization_reliable
        stable_scene = (move.stable_scene_at_dispatch and self._navigation_coordinates_stable()
            and any(row[0] in {"approach", "collect", "avoid", "attack", "interact"}
                for row in move.targets))
        if blocked and stable_scene:
            self._record_blocked_transition(move)
        observed_duration = max(.03, float(move.requested_duration_s))
        if localization_reliable and (movement_confirmed or not movement_attempted):
            self._learn_movement_dynamics(move.keys, move.validated_displacement
                if movement_confirmed else displacement, observed_duration,
                motion=self.strategy["controls"].get("motion"))
        if move.frontier_probe is not None and move.confirmed_at is not None and localization_reliable:
            _node, probe_keys = move.frontier_probe
            node = self._position_cell(move.origin)
            visit_key = node, probe_keys
            self.frontier_visits[visit_key] = self.frontier_visits.get(visit_key, 0) + 1
        if localization_reliable and move.validated_displacement is not None and move.keys:
            old = self.effects.get(move.keys)
            validated = move.validated_displacement
            self.effects[move.keys] = (validated if old is None else
                tuple(.65 * a + .35 * b for a, b in zip(old, validated)))
            if stable_scene:
                self._record_transition(move, point)
        outcomes = []
        for kind, descriptor, target, priority in move.targets:
            current = self._visible_objects_by_identity.get(
                _target_identity(kind, descriptor, target))
            proximity_stagnant = False
            visual_effect_observed = False
            if not localization_reliable:
                outcome = "unreliable_localization"
            elif blocked and kind in {"collect", "approach", "interact", "avoid"}:
                outcome = "blocked_movement"
            elif current:
                region_radius = (self.player.size * .5
                    if kind in {"approach", "collect", "interact"} else 0.0)
                near = self._geometry_distance_for_observation(
                    point, current, region_radius) <= max(
                    2.0, self.player.size * .15)
                if near and self.player.confidence >= DESCRIPTOR_CONFIDENCE_MIN and kind in {"collect", "approach", "interact"}:
                    outcome = "reached"
                    progress_key = _target_identity(kind, descriptor, target)
                    progress = self.target_progress.get(progress_key)
                    if progress is None:
                        initial_distance = self._geometry_distance_for_observation(
                            move.origin, target,
                            region_radius)
                        progress = {"origin": move.origin,
                            "initial_distance": initial_distance,
                            "last_distance": initial_distance,
                            "cumulative_progress": 0.0,
                            "best_distance": initial_distance,
                            "last_action_id": None}
                    current_distance = self._geometry_distance_for_observation(point, current,
                        region_radius)
                    immediate_progress = progress["last_distance"] - current_distance
                    progress["cumulative_progress"] = (progress.get(
                        "cumulative_progress", 0.0) + immediate_progress)
                    progress["last_distance"] = current_distance
                    progress["last_progress_delta"] = immediate_progress
                    progress["last_action_id"] = move.action_id
                    self.target_progress[progress_key] = progress
                    proximity_stagnant = immediate_progress <= 2 and (
                        movement_attempted or bool(move.strategies))
                else:
                    target_vector = self._geometry_vector_for_observation(
                        move.origin, current)
                    move_vector = self._expected_direction(move.keys)
                    alignment = (sum(a * b for a, b in zip(target_vector, move_vector)) /
                        max(1e-6, hypot(*target_vector) * hypot(*move_vector)))
                    detour = (movement_confirmed and self._target_direct_blocked(
                        (kind, descriptor, current, priority), move.origin) and
                        abs(alignment) < .75)
                    progress_key = _target_identity(kind, descriptor, target)
                    progress = self.target_progress.get(progress_key)
                    if progress is None:
                        initial_distance = self._geometry_distance_for_observation(
                            move.origin, target,
                            region_radius)
                        progress = {"origin": move.origin,
                            "initial_distance": initial_distance,
                            "last_distance": initial_distance,
                            "cumulative_progress": 0.0,
                            "best_distance": initial_distance,
                            "last_action_id": None}
                    current_distance = self._geometry_distance_for_observation(point, current,
                        region_radius)
                    previous_distance = progress["last_distance"]
                    immediate_progress = (current_distance - previous_distance if kind == "avoid"
                                          else previous_distance - current_distance)
                    progress["cumulative_progress"] = progress.get("cumulative_progress", 0.0) + immediate_progress
                    progress["best_distance"] = min(progress.get("best_distance", current_distance), current_distance)
                    oscillating = progress.get("last_progress_delta", 0.0) * immediate_progress < -4.0
                    if not movement_confirmed:
                        outcome = "movement_unconfirmed"
                    elif detour and current_distance > progress["last_distance"] + 2:
                        outcome = "temporary_detour"
                    elif oscillating:
                        outcome = "no_progress"
                    elif immediate_progress > 2:
                        outcome = "distance_improved"
                    elif immediate_progress < -2:
                        outcome = "movement_away"
                    else:
                        outcome = "no_progress"
                    progress["last_distance"] = current_distance
                    progress["last_progress_delta"] = immediate_progress
                    progress["last_action_id"] = move.action_id
                    self.target_progress[progress_key] = progress
            elif (self.player.confidence >= DESCRIPTOR_CONFIDENCE_MIN and
                    self._geometry_distance_for_observation(point, target,
                        self.player.size * .5 if kind in {"approach", "collect", "interact"}
                        else 0.0) <= max(2.0, self.player.size * .15)):
                outcome = ("target_disappeared_near" if kind == "collect" else
                    "target_disappeared" if kind in {"approach", "avoid", "attack"} else
                    "interaction_effect_unconfirmed")
            elif kind == "interact" and "interact" in move.strategies:
                outcome = "interaction_effect_observed"
            elif kind == "attack" and "attack" in move.strategies:
                outcome = "attack_effect_observed"
            else:
                outcome = "target_lost"
            key = kind, descriptor
            target_identity = _target_identity(kind, descriptor, target)
            key = target_identity[:2]
            visual_effect_observed = (current is None and kind in {"attack", "interact"}
                and outcome in {"target_disappeared", "interaction_effect_unconfirmed",
                    "attack_effect_observed"})
            if outcome in {"distance_improved", "temporary_detour", "collected",
                           "interaction_completed", "interaction_effect_observed",
                           "attack_effect_observed"}:
                self.target_failures.pop(target_identity, None)
                self.target_failure_positions.pop(target_identity, None)
            elif outcome in {"movement_away", "no_progress", "blocked_movement", "target_lost"} or proximity_stagnant:
                self.target_failures[target_identity] = self.target_failures.get(
                    target_identity, 0) + 1
                self.target_failure_positions[target_identity] = (
                    current.point if current else target.point)
            if outcome in {"distance_improved", "movement_away", "no_progress", "blocked_movement",
                           "temporary_detour"}:
                signal = {"distance_improved": 1, "movement_away": 0,
                    "blocked_movement": 0,
                    "no_progress": .25, "temporary_detour": .65}[outcome]
                self.reliability[key] = .85 * self.reliability.get(key, .65) + .15 * signal
            outcomes.append({"behaviour": kind, "target_id": _component_id(target),
                             "descriptor": descriptor, "class_id": target.semantic_class_id,
                             "priority": priority,
                             "outcome": outcome})
            if target.semantic_alternatives:
                outcomes[-1]["semantic_alternatives"] = target.semantic_alternatives
                outcomes[-1]["visual_effect_observed"] = visual_effect_observed
                continue
            if outcome == "target_disappeared_near" and move.action_id:
                pending = self.pending_achievement_confirmations.get(target_identity, {})
                evidence = pending.get(str(move.action_id), {})
                if evidence.get("resource_increase"):
                    outcome = "collection_confirmed"
                    pending.pop(str(move.action_id), None)
                    if not pending:
                        self.pending_achievement_confirmations.pop(target_identity, None)
                    self.resolved_targets.add(target_identity)
                    self.resolved_target_points[target_identity] = target.point
                    self.target_failures.pop(target_identity, None)
                    self.target_failure_positions.pop(target_identity, None)
                    if self.selected_target == target_identity:
                        self.selected_target = None
                        self.selected_target_point = None
                        self.selected_target_size = 0.0
                else:
                    self._store_achievement_confirmation(target_identity, move.action_id, {**evidence,
                        "target_disappeared_near": True, "observed_at": self.now,
                        "target_point": target.point})
            elif kind in {"attack", "interact"} and outcome in {
                    "target_disappeared", "interaction_effect_unconfirmed",
                    "attack_effect_observed"} and move.action_id:
                self._store_achievement_confirmation(target_identity, move.action_id,
                    {"visual_effect_observed": True,
                    "outcome": outcome, "observed_at": self.now,
                    "target_point": target.point})
                outcome = "effect_inconclusive"
                self.last_action_outcome = "effect_inconclusive"
            elif kind in {"attack", "interact"} and current is not None:
                changed_visually = (hypot(*self._relative_position_for_observation(
                    target.point, current)) >=
                    max(4.0, target.size * .25) or
                    abs(current.size - target.size) >= max(3.0, target.size * .2))
                if changed_visually:
                    self._store_achievement_confirmation(target_identity, move.action_id or "unknown", {
                        "visual_effect_observed": True, "outcome": outcome,
                        "observed_at": self.now, "target_point": current.point})
                    outcome = "visual_effect_observed"
                    self.last_action_outcome = "visual_effect_observed"
            outcomes[-1]["outcome"] = outcome
            outcomes[-1]["input_execution_confirmed"] = move.confirmed_at is not None
            outcomes[-1]["visual_effect_observed"] = (visual_effect_observed or
                outcome in {"visual_effect_observed", "target_disappeared_near"})
            outcomes[-1]["achievement_confirmed"] = outcome in {
                "achievement_confirmed", "collection_confirmed"}
            outcomes[-1]["effect_inconclusive"] = outcome == "effect_inconclusive"
            outcomes[-1]["gameplay_failure_confirmed"] = outcome in {
                "blocked_movement", "movement_away", "no_progress"}
            if kind in {"attack", "interact"}:
                if outcome in {"effect_inconclusive", "visual_effect_observed"}:
                    self.reliability[key] = .85 * self.reliability.get(key, .65) + .15 * (
                        .25 if outcome == "effect_inconclusive" else .65)
            if outcome in {"collected", "interaction_completed"}:
                resolved_identity = _target_identity(kind, descriptor, target)
                self.resolved_targets.add(resolved_identity)
                self.resolved_target_points[resolved_identity] = target.point
                if self.selected_target == _target_identity(kind, descriptor, target):
                    self.selected_target = None
                    self.selected_target_point = None
        if not outcomes and not blocked and not movement_attempted:
            return None
        if move.action_id:
            per_target = self.action_target_outcomes.setdefault(str(move.action_id), {})
            precedence = {"input_execution_confirmed": 1, "visual_effect_observed": 2,
                "effect_inconclusive": 3, "gameplay_failure_confirmed": 4,
                "input_execution_failed": 4, "achievement_confirmed": 5}
            for row in outcomes:
                target_key = (row.get("behaviour"), row.get("class_id") or tuple(row.get("descriptor") or ()),
                    row.get("target_id"))
                outcome = row.get("outcome")
                if outcome:
                    previous_target_outcome = per_target.get(target_key)
                    if precedence.get(outcome, 0) >= precedence.get(previous_target_outcome, 0):
                        per_target[target_key] = outcome
            # One dispatched input can guide several behaviours. Resolve their
            # evidence together so a later neutral row cannot overwrite a win.
            if any(row.get("achievement_confirmed") for row in outcomes):
                final_outcome, measurement = "achievement_confirmed", True
            elif any(row.get("gameplay_failure_confirmed") for row in outcomes):
                final_outcome, measurement = "gameplay_failure_confirmed", True
            elif any(row.get("effect_inconclusive") for row in outcomes):
                final_outcome, measurement = "effect_inconclusive", False
            elif any(row.get("visual_effect_observed") for row in outcomes):
                final_outcome, measurement = "visual_effect_observed", False
            elif move.confirmed_at is not None:
                final_outcome, measurement = "input_execution_confirmed", False
            else:
                final_outcome, measurement = None, False
            if final_outcome is not None:
                self._record_action_outcome(move.action_id, final_outcome,
                    measurement=measurement)
        result = {"blocked": blocked, "displacement": displacement,
                  "input_execution_completed": move.confirmed_at is not None,
                  "input_execution_confirmed": move.confirmed_at is not None,
                  "movement_confirmed": movement_confirmed, "outcomes": outcomes,
                  "visual_effect_observed": any(row.get("visual_effect_observed")
                      for row in outcomes),
                  "achievement_confirmed": any(row.get("achievement_confirmed")
                      for row in outcomes),
                  "effect_inconclusive": any(row.get("effect_inconclusive")
                      for row in outcomes),
                  "gameplay_failure_confirmed": any(row.get("gameplay_failure_confirmed")
                      for row in outcomes),
                  "movement_status": ("unreliable_localization" if not localization_reliable else
                    "unexpected_movement" if movement_confirmed and move.unexpected_movement
                    else "moved" if movement_confirmed else "blocked" if blocked else "no_movement"),
                  "guided_behaviours": move.strategies}
        self._append_evidence(result)
        if move.action_id and move.confirmed_at is None:
            self._record_action_outcome(move.action_id, "input_execution_confirmed")
        self._active_behaviour_stage()
        return result

    def _append_evidence(self, record, *, source_observation_id=None):
        self.evidence_sequence += 1
        evidence = dict(record)
        evidence["evidence_sequence"] = self.evidence_sequence
        source_observation_id = (source_observation_id or
            evidence.get("source_observation_id") or self.observation_id)
        if source_observation_id is not None:
            evidence["source_observation_id"] = str(source_observation_id)
        self.evidence.append(evidence)
        return evidence

    def _record_action_outcome(self, action_id, outcome, *, measurement=False):
        if action_id is None:
            return
        action_id = str(action_id)
        self.last_action_outcome_action_id = action_id
        previous = self.action_outcomes.get(action_id)
        # A later execution/status update cannot downgrade a target achievement
        # already confirmed for this same dispatched action.
        precedence = {"input_execution_confirmed": 1, "visual_effect_observed": 2,
            "effect_inconclusive": 3, "gameplay_failure_confirmed": 4,
            "input_execution_failed": 4, "achievement_confirmed": 5}
        effective_outcome = (previous if previous is not None and
            precedence.get(previous, 0) >= precedence.get(outcome, 0) else outcome)
        self.last_action_outcome = effective_outcome
        self.action_outcomes[action_id] = effective_outcome
        if self.behaviour_sequence_index < len(self.behaviour_sequence_state):
            state = self.behaviour_sequence_state[self.behaviour_sequence_index]
            if state.get("last_action_id") == action_id:
                if state.get("direct") and effective_outcome == "input_execution_confirmed":
                    state["verification_received"] = True
                    if state.get("verification_deadline_s") is None:
                        state["state"] = "awaiting_verification"
                        state["verification_deadline_s"] = self.now + self.stage_verification_window_s
                if effective_outcome == "achievement_confirmed":
                    state["verification_received"] = True
                    state["verification_outcome"] = "achievement_confirmed"
                if measurement:
                    state["verification_received"] = True
                    state["verification_outcome"] = effective_outcome
                elif (outcome in {"input_execution_confirmed", "visual_effect_observed",
                        "effect_inconclusive"} and
                        state.get("state") != "awaiting_verification" and
                        not state.get("verification_received")):
                    state["state"] = "awaiting_verification"
                    state["verification_deadline_s"] = (float(
                        state.get("attempt_started_at_s", self.now)) +
                        max(0.1, float(self.stage_verification_window_s)))
        while len(self.action_outcomes) > 128:
            expired = next((key for key in self.action_outcomes if not any(
                key in pending for pending in self.pending_achievement_confirmations.values())),
                None)
            if expired is None:
                break
            self.action_outcomes.pop(expired, None)

    def strategic_measurement_started(self, request_id, source_timestamp_s, timeout_s):
        """Bind a post-action stage attempt to one real measurement request."""
        if self.behaviour_sequence_index >= len(self.behaviour_sequence_state):
            return
        state = self.behaviour_sequence_state[self.behaviour_sequence_index]
        if (state.get("state") != "awaiting_verification" or
                state.get("verification_request_id") is not None or
                state.get("attempt_started_at_s") is None or
                float(source_timestamp_s) < float(state["attempt_started_at_s"])):
            return
        state["verification_request_id"] = str(request_id)
        request_deadline = float(source_timestamp_s) + max(0.1, float(timeout_s))
        state["verification_deadline_s"] = max(
            float(state.get("verification_deadline_s") or request_deadline),
            request_deadline)

    def strategic_measurement_finished(self, request_id, *, success):
        """Resolve only the stage attempt correlated with this request."""
        if self.behaviour_sequence_index >= len(self.behaviour_sequence_state):
            return
        state = self.behaviour_sequence_state[self.behaviour_sequence_index]
        if state.get("verification_request_id") != str(request_id):
            return
        state["verification_received"] = True
        state["verification_outcome"] = ("measurement_processed" if success
            else "measurement_failed")
        self._active_behaviour_stage()

    @property
    def settling(self):
        return bool(self.pending and self.pending.keys and
                    self.pending.confirmed_at is not None and
                    self.strategy["controls"]["motion"] == "discrete")

    def _target_retry_eligible(self, kind, descriptor, obj):
        identity = _target_identity(kind, descriptor, obj)
        if self.target_failures.get(identity, 0) < TARGET_RESELECTION_FAILURES:
            return True
        failed_point = self.target_failure_positions.get(identity)
        if (failed_point is not None and not obj.reused_unchanged and
                dist(failed_point, obj.point) >= max(4.0, obj.size * .5)):
            self.target_failures.pop(identity, None)
            self.target_failure_positions.pop(identity, None)
            return True
        return False

    @staticmethod
    def _guidance_matches(row, kind, descriptor, class_id):
        if row.get("behaviour") != kind:
            return False
        if row.get("class_id"):
            return row["class_id"] == class_id
        return _descriptor(row.get("target")) == descriptor

    def _target_guidance(self, kind, descriptor, obj):
        return next((row for row in (self.strategy or {}).get("guidance", ())
            if self._guidance_matches(row, kind, descriptor, obj.semantic_class_id)), {})

    @staticmethod
    def _spatial_stage(stage):
        return stage["behaviour"] in {"approach", "collect", "avoid"}

    @staticmethod
    def _candidate_condition_applies(stage, condition):
        if condition["kind"] not in {"distance", "relative_position"} or not stage.get("target"):
            return False
        if condition.get("class_id"):
            return condition["class_id"] == stage.get("class_id")
        return _descriptor(condition.get("target")) == _descriptor(stage["target"])

    def _current_localization(self, item):
        return (item is not None and item.confidence >= DESCRIPTOR_CONFIDENCE_MIN and
            (self.observation_id is None or item.observation_id is None or
                item.observation_id == self.observation_id))

    @property
    def localization_rejection(self):
        if self.player is None:
            return self._localization_rejection_reason
        if not self._current_localization(self.player):
            return "location_below_execution_confidence"
        return None

    def targets(self):
        player = self.player if self._current_localization(self.player) else None
        if not self.visible:
            return ()
        stage = self._active_behaviour_stage()
        while stage is not None and self.behaviour_sequence_state[
                self.behaviour_sequence_index]["state"] == "pending":
            stage_action_outcome = self.action_outcomes.get(
                str(self.last_stage_action_id)) if self.last_stage_action_id else None
            terminal_outcomes = {"input_execution_confirmed", "visual_effect_observed",
                "achievement_confirmed", "effect_inconclusive",
                "gameplay_failure_confirmed", "input_execution_failed"}
            impossible = any(condition["kind"] == "action_outcome" and
                stage_action_outcome in terminal_outcomes and
                stage_action_outcome != condition["outcome"]
                for condition in stage["start_conditions"])
            if not impossible:
                break
            self.behaviour_sequence_state[self.behaviour_sequence_index]["state"] = "skipped"
            stage = self._active_behaviour_stage()
        if stage is not None and self.behaviour_sequence_state[
                self.behaviour_sequence_index]["state"] == "pending":
            if not all(self._condition_met(condition,
                    action_id=self.last_stage_action_id)
                    for condition in stage["start_conditions"]
                    if not self._candidate_condition_applies(stage, condition)):
                return ()
        candidates = []
        for kind, identity, detected, priority in self.visible:
            for target in detected:
                class_id = target.semantic_class_id
                stage_matches = stage is not None and self._guidance_matches(
                    stage, kind, identity, class_id)
                if (not self._current_localization(target) or
                        (not stage_matches and target.semantic_behaviour is not None
                            and target.semantic_behaviour != kind) or
                        (stage is not None and not stage_matches) or
                        self._stage_suppresses_target(kind, identity, class_id)):
                    continue
                target_identity = _target_identity(kind, identity, target)
                if target_identity in self.resolved_targets or not self._target_retry_eligible(
                        kind, identity, target):
                    continue
                if stage is not None and any(not self._condition_met(condition, candidate=target)
                        for condition in stage.get("start_conditions", ())
                        if self._candidate_condition_applies(stage, condition)):
                    continue
                if player is None:
                    guidance = self._target_guidance(kind, identity, target)
                    binding = self._action_binding((stage or {}).get("action_name") or
                        target.semantic_action or guidance.get("action_name") or kind)
                    if not (binding.get("key") or binding.get("mouse_button")):
                        continue
                failures = self.target_failures.get(target_identity, 0)
                target_priority = (stage.get("priority", 1.0) if stage_matches else
                    target.semantic_priority if target.semantic_priority is not None else priority)
                candidates.append((kind, identity, target, target_priority, failures))
        eligible = candidates
        if not eligible:
            self.selected_target = None
            self.selected_target_resource_urgent = False
            self.selected_target_point = None
            self.selected_target_size = 0.0
            return ()
        if stage is not None:
            state = self.behaviour_sequence_state[self.behaviour_sequence_index]
            if state["state"] == "pending":
                state["state"] = "running"
        selected = next((row for row in eligible if self.selected_target ==
            _target_identity(row[0], row[1], row[2])), None)
        target_distances = {id(row[2]):
            (self._geometry_distance_for_observation(player.point, row[2],
                player.size * .5) if player is not None else 0.0) for row in eligible}
        def precedence(row):
            class_id = row[2].semantic_class_id
            critical = self._critical_resource(row[1], class_id)
            return (stage is None and bool(class_id) and critical, row[3], critical)

        def rank(row):
            return (*precedence(row), -row[4], -target_distances[id(row[2])],
                -_component_id(row[2]))

        best = max(eligible, key=rank)
        best_urgent = precedence(best)[0]
        selected_urgent = selected is not None and precedence(selected)[0]
        urgency_ended = self.selected_target_resource_urgent and not selected_urgent
        if selected is None or best_urgent > selected_urgent or urgency_ended:
            selected = best
            self.selected_target = _target_identity(selected[0], selected[1], selected[2])
        self.selected_target_resource_urgent = precedence(selected)[0]
        self.selected_target_point = selected[2].point
        self.selected_target_size = selected[2].size
        ordered = [selected]
        ordered.extend(sorted((row for row in eligible if row is not selected),
            key=rank, reverse=True))
        return tuple(row[:4] for row in ordered)

    def _action_binding(self, name):
        controls = (self.strategy or {}).get("controls", {})
        return next((row for row in controls.get("actions", ())
            if row["name"] == name), controls.get(name, {})
            if name in {"attack", "interact", "shoot"} else {})

    def unlocalized_action(self, step):
        """Evaluate native actions using only the evidence they require."""
        if not self.strategy:
            return step, (), ()
        stage = self._active_behaviour_stage()
        available = False
        if stage is not None:
            state = self.behaviour_sequence_state[self.behaviour_sequence_index]
            available = (not state.get("last_action_id") and
                state["state"] != "awaiting_verification" and
                state["attempts"] < stage["max_attempts"] and
                all(self._condition_met(condition, action_id=self.last_stage_action_id)
                    for condition in stage.get("start_conditions", ())
                    if not self._candidate_condition_applies(stage, condition)))
        if stage is not None and available:
            kind = stage["behaviour"]
            identity = _descriptor(stage.get("target"))
            name = stage.get("action_name") or kind
            binding = self._action_binding(name)
            if kind == "wait":
                return {**step, "keys": [], "mouse_buttons": [], "mouse_position": None,
                    "wait": True, "stage_id": stage["id"],
                    "duration_ms": stage.get("duration_ms", 200)}, ("wait",), ()
            if not self._spatial_stage(stage) and (stage.get("action_name") or
                    kind in {"attack", "interact", "shoot"}):
                objects = [obj for _, descriptor, rows, _ in self.visible
                    if descriptor == identity for obj in rows
                    if self._current_localization(obj) and
                        (not stage.get("class_id") or obj.semantic_class_id == stage["class_id"]) and
                        _target_identity(kind, descriptor, obj) not in self.resolved_targets and
                        self._target_retry_eligible(kind, descriptor, obj) and
                        all(self._condition_met(condition, candidate=obj)
                            for condition in stage.get("start_conditions", ())
                            if self._candidate_condition_applies(stage, condition))]
                target = max(objects, key=lambda obj: obj.confidence, default=None)
                if identity is None or target is not None:
                    changed = self._direct_step(step, binding, target)
                    if changed is not None:
                        targets = ((kind, identity, target, stage.get("priority", 1.0)),) \
                            if target is not None else ()
                        return {**changed, "stage_id": stage["id"],
                            "duration_ms": stage.get("duration_ms", 200)}, (kind,), targets
        if (self._current_localization(self.player) or stage is not None and
                self.behaviour_sequence_state[self.behaviour_sequence_index]["state"]
                in {"running", "awaiting_verification"}):
            return step, (), ()
        candidates = []
        for kind, identity, objects, priority in self.visible:
            for obj in objects:
                class_id = obj.semantic_class_id
                if ((stage is not None and self._guidance_matches(stage, kind, identity, class_id)) or
                        self._stage_suppresses_target(kind, identity, class_id)):
                    continue
                row = self._target_guidance(kind, identity, obj)
                name = obj.semantic_action or row.get("action_name") or kind
                if (not self._current_localization(obj) or
                        _target_identity(kind, identity, obj) in self.resolved_targets or
                        self._stage_action_exhausted(kind, identity, name, class_id) or
                        not self._target_retry_eligible(kind, identity, obj)):
                    continue
                changed = self._direct_step(step, self._action_binding(name), obj)
                if changed is not None and priority > 0:
                    candidates.append((priority * obj.confidence, changed,
                        (kind, identity, obj, priority)))
        if candidates:
            _, changed, target_row = max(candidates, key=lambda row: row[0])
            return changed, (target_row[0],), (target_row,)
        if self.strategy.get("shoot") or self.strategy.get("gameplay_policy"):
            changed = self._direct_step(step, self._action_binding("shoot"))
            if changed is not None:
                return changed, ("shoot",), ()
        return step, (), ()

    def _direct_step(self, step, binding, target=None):
        key, button = binding.get("key"), binding.get("mouse_button")
        if not (key or button) or (button and target is None):
            return None
        point = None
        if button:
            width, height = self.viewport
            point = [target.point[0] / max(1, width), target.point[1] / max(1, height)]
        return {**step, "keys": [key] if key else [], "mouse_buttons": [button] if button else [],
            "mouse_position": point}

    def _active_behaviour_stage(self, *, evaluate_conditions=True):
        sequence = (self.strategy or {}).get("behaviour_sequence", ())
        while self.behaviour_sequence_index < len(sequence) and \
                self.behaviour_sequence_state[self.behaviour_sequence_index]["state"] in {
                    "succeeded", "failed", "skipped"}:
            self.behaviour_sequence_index += 1
        if self.behaviour_sequence_index >= len(sequence):
            return None
        stage = sequence[self.behaviour_sequence_index]
        if not evaluate_conditions:
            return stage
        state = self.behaviour_sequence_state[self.behaviour_sequence_index]
        action_id = state.get("last_action_id") or self.last_stage_action_id
        if any(self._condition_met(condition, action_id=action_id)
                for condition in stage.get("interrupt_conditions", ())):
            state["state"] = "failed"
            self.last_stage_action_id = action_id or self.last_stage_action_id
            return self._active_behaviour_stage()
        if state["state"] in {"running", "awaiting_verification"}:
            success_conditions = stage.get("success_conditions", ())
            verification_ready = (state["state"] != "awaiting_verification" or
                state.get("verification_received") or
                (self._spatial_stage(stage) and
                    self.action_outcomes.get(str(state.get("last_action_id"))) ==
                        "input_execution_confirmed" and not any(
                    condition["kind"] == "objective_progress" for condition in success_conditions)))
            explicit_success = (bool(success_conditions) and verification_ready and
                all(self._condition_met(condition, action_id=action_id)
                    for condition in success_conditions))
            correlated_achievement = (not success_conditions and action_id is not None and
                state.get("verification_received") and
                self.action_outcomes.get(str(action_id)) == "achievement_confirmed")
            native_completion = (not success_conditions and state.get("direct") and
                self.action_outcomes.get(str(action_id)) in {"input_execution_confirmed",
                    "visual_effect_observed", "achievement_confirmed"})
            stage_target_key = stage.get("class_id") or _descriptor(stage.get("target"))
            target_outcomes = {value for key, value in self.action_target_outcomes.get(
                str(state.get("last_action_id")), {}).items()
                if key[:2] == (stage["behaviour"], stage_target_key)}
            reached_target = (not success_conditions and stage["behaviour"] == "approach" and
                "reached" in target_outcomes)
            if explicit_success or correlated_achievement or native_completion or reached_target:
                state["state"] = "succeeded"
                self.last_stage_action_id = action_id or self.last_stage_action_id
                return self._active_behaviour_stage()
            outcome = self.action_outcomes.get(str(action_id)) if action_id else None
            verified_failure = (state.get("verification_received") and outcome in {
                "effect_inconclusive", "gameplay_failure_confirmed",
                "input_execution_failed"}) or (
                state.get("verification_outcome") in {"measurement_processed",
                    "measurement_failed"} and not correlated_achievement and
                not explicit_success)
            verification_expired = (state["state"] == "awaiting_verification" and
                state.get("verification_deadline_s") is not None and
                self.now >= state["verification_deadline_s"])
            partial_movement = (self._spatial_stage(stage) and not state.get("direct") and
                outcome in {"input_execution_confirmed", "visual_effect_observed"} and
                bool(target_outcomes & {"distance_improved", "temporary_detour"}) and
                not any(condition["kind"] == "objective_progress" for condition in success_conditions))
            blocked_movement = (self._spatial_stage(stage) and
                outcome in {"input_execution_confirmed", "visual_effect_observed"} and
                bool(target_outcomes & {"blocked_movement", "no_progress", "movement_away", "target_lost"}))
            if partial_movement or verified_failure or verification_expired or blocked_movement:
                self.last_stage_action_id = action_id or self.last_stage_action_id
                if partial_movement:
                    state["attempts"] = max(0, state["attempts"] - 1)
                    self.behaviour_sequence_attempts[stage["id"]] = state["attempts"]
                elif state.get("attempts", 0) >= stage["max_attempts"]:
                    state["state"] = "failed"
                    return self._active_behaviour_stage()
                state["state"] = "pending"
                state["last_action_id"] = None
                state["verification_deadline_s"] = None
                state["verification_request_id"] = None
                state["verification_received"] = False
                state["verification_outcome"] = None
        return stage

    def _stage_action_exhausted(self, kind, identity, action_name, class_id=None):
        stage = self._active_behaviour_stage()
        index = self.behaviour_sequence_index
        if (stage is None or index >= len(self.behaviour_sequence_state) or
                not self._guidance_matches(stage, kind, identity, class_id) or
                (action_name and stage.get("action_name") != action_name)):
            if (stage is not None and self._guidance_matches(stage, kind, identity, class_id)):
                return False
            return any(state.get("state") == "failed" and
                self._guidance_matches(failed_stage, kind, identity, class_id) and action_name and
                failed_stage.get("action_name") == action_name
                for failed_stage, state in zip(
                    (self.strategy or {}).get("behaviour_sequence", ()),
                    self.behaviour_sequence_state))
        state = self.behaviour_sequence_state[index]
        return (state.get("state") in {"failed", "awaiting_verification"} or
            (state.get("state") == "running" and
             state.get("attempts", 0) >= stage["max_attempts"]))

    def _stage_suppresses_target(self, kind, identity, class_id=None):
        stage = self._active_behaviour_stage()
        index = self.behaviour_sequence_index
        if (stage is None or index >= len(self.behaviour_sequence_state) or
                not self._guidance_matches(stage, kind, identity, class_id)):
            if (stage is not None and self._guidance_matches(stage, kind, identity, class_id)):
                return False
            return any(state.get("state") == "failed" and
                self._guidance_matches(failed_stage, kind, identity, class_id)
                for failed_stage, state in zip(
                    (self.strategy or {}).get("behaviour_sequence", ()),
                    self.behaviour_sequence_state))
        state = self.behaviour_sequence_state[index]
        return (state.get("state") in {"awaiting_verification", "failed"} or
            (state.get("state") not in {"succeeded", "skipped"} and
             state.get("attempts", 0) >= stage["max_attempts"]))

    def _condition_met(self, condition, *, action_id=None, candidate=None):
        kind, operator, expected = condition["kind"], condition["operator"], condition["value"]
        def compare(actual, wanted):
            if actual is None or wanted is None:
                return False
            try:
                comparison = {"eq": lambda: actual == wanted,
                    "ne": lambda: actual != wanted, "lt": lambda: actual < wanted,
                    "le": lambda: actual <= wanted, "gt": lambda: actual > wanted,
                    "ge": lambda: actual >= wanted}.get(operator)
                return bool(comparison()) if comparison is not None else False
            except TypeError:
                return False
        if kind in {"resource", "objective_progress"}:
            name = _canonical_indicator_identifier(condition["indicator"])
            if kind == "resource":
                actual = next((value for indicator, value in
                    self.resource_measurement_values.items()
                    if _canonical_indicator_identifier(indicator) == name), None)
            else:
                evidence = self.latest_indicator_progress_evidence.get(name)
                state = (self.behaviour_sequence_state[self.behaviour_sequence_index]
                    if self.behaviour_sequence_index < len(self.behaviour_sequence_state)
                    else {})
                attempt_started = state.get("attempt_started_at_s")
                if (evidence is None or action_id is None or attempt_started is None or
                        evidence["timestamp_s"] < float(attempt_started) or
                        str(action_id) not in evidence["action_ids"]):
                    return False
                actual = evidence["value"]
            return compare(actual, expected)
        if kind == "action_outcome":
            outcome = self.action_outcomes.get(str(action_id)) if action_id else None
            if action_id and condition.get("target"):
                descriptor = _descriptor(condition["target"])
                matching = [value for (_behaviour, identity, _target_id), value in
                    self.action_target_outcomes.get(str(action_id), {}).items()
                    if (identity == condition["class_id"] if condition.get("class_id") else
                        (identity == descriptor or isinstance(identity, str) and
                        self._identity_descriptor((_behaviour, identity, _target_id)) == descriptor))]
                if not matching:
                    return False
                precedence = {"input_execution_confirmed": 1,
                    "visual_effect_observed": 2, "effect_inconclusive": 3,
                    "gameplay_failure_confirmed": 4,
                    "input_execution_failed": 4, "achievement_confirmed": 5}
                outcome = max(matching, key=lambda item: precedence.get(item, 0))
            return (outcome == condition["outcome"] if operator == "eq" else
                outcome != condition["outcome"] if operator == "ne" and outcome is not None
                else False)
        descriptor = (_descriptor(condition["target"])
            if condition.get("target") else None)
        objects = ((candidate,) if candidate is not None else
            self._visible_objects_by_descriptor.get(descriptor, ()))
        if condition.get("class_id"):
            objects = [obj for obj in objects if obj.semantic_class_id == condition["class_id"]]
        objects = [obj for obj in objects if self._current_localization(obj)]
        if kind == "threat":
            return compare(1 if objects else 0, expected)
        if not self._current_localization(self.player) or not objects:
            return False
        target = min(objects, key=lambda obj: self._geometry_distance_for_observation(
            self.player.point, obj, self.player.size * .5))
        dx, dy = self._relative_position_for_observation(self.player.point, target)
        distance = self._geometry_distance_for_observation(self.player.point, target,
            self.player.size * .5)
        if kind == "distance":
            return compare(distance, expected)
        relation = condition["relation"]
        if relation == "left":
            return dx < 0 and (expected is None or compare(dx, expected))
        if relation == "right":
            return dx > 0 and (expected is None or compare(dx, expected))
        if relation == "above":
            return dy < 0 and (expected is None or compare(dy, expected))
        if relation == "below":
            return dy > 0 and (expected is None or compare(dy, expected))
        threshold = expected if expected is not None else max(16.0,
            (self.player.size + target.size) * .8)
        relation_met = distance <= threshold if relation == "near" else distance >= threshold
        return relation_met and (expected is None or compare(distance, expected))
    def _advance_behaviour_sequence(self):
        stage = self._active_behaviour_stage()
        if stage is None:
            return None
        return self.behaviour_sequence_state[self.behaviour_sequence_index]["state"]

    def _effective_priority(self, descriptor, priority):
        return priority

    def _critical_resource(self, descriptor, class_id=None):
        """Return temporary survival urgency without rewriting strategic priority."""
        if not self.strategy:
            return False
        descriptor_map = dict(zip(("colour", "shape", "size"), descriptor))
        for association in self.strategy.get("resource_associations", ()):
            if not isinstance(association, dict) or (
                    association.get("class_id") != class_id if association.get("class_id")
                    else association.get("target") != descriptor_map):
                continue
            threshold = association.get("critical_threshold")
            indicator = str(association.get("resource_indicator", "")).strip().casefold()
            measured = next((value for name, value in self.resource_measurement_values.items()
                if str(name).casefold() == indicator), None)
            if (type(threshold) in (int, float) and type(measured) in (int, float)
                    and isfinite(threshold) and isfinite(measured) and measured <= threshold):
                return True
        return False

    def _has_pending_collection_for_resource(self, resource_name, action_ids):
        name = str(resource_name).strip().casefold()
        action_ids = set(action_ids)
        associations = self.strategy.get("resource_associations", ()) if self.strategy else ()
        for identity, pending in self.pending_achievement_confirmations.items():
            kind, semantic, _target_id = identity
            descriptor = self._identity_descriptor(identity)
            if kind != "collect" or name not in _target_resource_names(descriptor, associations,
                    class_id=semantic if isinstance(semantic, str) else None):
                continue
            if any(action_id in action_ids and evidence.get("target_disappeared_near")
                    for action_id, evidence in pending.items()):
                return True
        return False

    def _record_resource_depletion(self, request_id, resource_changes, action_ids,
                                   measurement_interval, indicator_intervals=None,
                                   action_ids_by_indicator=None):
        if request_id in self.resource_depletion_processed_requests:
            return
        self.resource_depletion_processed_requests.add(request_id)
        while len(self.resource_depletion_processed_requests) > 128:
            self.resource_depletion_processed_requests.pop()
        for name, change in resource_changes.items():
            normalized = str(name).strip().casefold()
            interval = next((value for key, value in (indicator_intervals or {}).items()
                if str(key).casefold() == normalized), measurement_interval)
            current_actions = next((value for key, value in (action_ids_by_indicator or {}).items()
                if str(key).casefold() == normalized), action_ids)
            if not isinstance(interval, (list, tuple)) or len(interval) != 2:
                continue
            start, end = interval
            if (not isinstance(start, (int, float)) or not isinstance(end, (int, float)) or
                    not isfinite(start) or not isfinite(end) or end <= start or
                    not isinstance(current_actions, (list, tuple, set)) or not current_actions):
                continue
            if (not isinstance(change, (int, float)) or isinstance(change, bool) or
                    not isfinite(change) or change >= 0 or
                    self._has_pending_collection_for_resource(name, current_actions)):
                continue
            samples = self.resource_depletion_samples.setdefault(
                normalized, deque(maxlen=9))
            samples.append(-float(change) / len(current_actions))

    def _resource_gain_exceeds_expected_use(self, descriptor, resource_changes,
                                            action_count):
        return any(row["sufficient"] and row["exceeds_expected_use"]
            for row in self._resource_use_estimates(descriptor, resource_changes,
                                                    action_count))

    def _resource_use_estimates(self, descriptor, resource_changes, action_count, *, class_id=None):
        if action_count <= 0:
            return []
        names = _target_resource_names(descriptor,
            self.strategy.get("resource_associations", ()) if self.strategy else (), class_id=class_id)
        estimates = []
        for name, change in resource_changes.items():
            normalized = str(name).strip().casefold()
            samples = self.resource_depletion_samples.get(normalized, ())
            if (normalized not in names or not isinstance(change, (int, float)) or
                    isinstance(change, bool) or not isfinite(change)):
                continue
            sufficient = len(samples) >= 2
            expected_use = median(samples) * action_count if samples else None
            residual_gain = (float(change) + expected_use
                if expected_use is not None else None)
            minimum_residual = (max(1.0, expected_use * .25)
                if expected_use is not None else None)
            estimates.append({
                "resource_indicator": str(name),
                "sample_count": len(samples),
                "expected_use": expected_use,
                "residual_gain": residual_gain,
                "minimum_residual": minimum_residual,
                "sufficient": sufficient,
                "exceeds_expected_use": bool(sufficient and
                    residual_gain > minimum_residual),
            })
        return estimates

    def _expected_direction(self, keys):
        observed = self.effects.get(tuple(keys))
        if observed is not None and hypot(*observed) >= 2:
            return observed
        direction = [0.0, 0.0]
        for row in self.strategy["controls"]["movement"] if self.strategy else ():
            if row["key"] in keys:
                vector = DIRECTION[row["direction"]]
                direction[0] += vector[0]
                direction[1] += vector[1]
        return tuple(direction)

    def _position_cell(self, point):
        cell_size = self.navigation_cell_size or max(12.0, min(self.viewport) * .08)
        return tuple(round(value / cell_size) for value in point)

    def _reset_navigation(self):
        """Clear episode-specific spatial knowledge, retaining validated step sizes."""
        self.navigation_graph_active = False
        self.movement_transitions.clear()
        self.movement_lengths = deque((hypot(*effect) for effect in self.effects.values()
            if hypot(*effect) >= 2), maxlen=21)
        if self.movement_lengths:
            self.navigation_cell_size = max(6.0, min(28.0,
                float(np.median(self.movement_lengths)) * .8))
        else:
            self.navigation_cell_size = None
        self.navigation_graph = nx.DiGraph()
        self.direction_states = {}
        self.blocked.clear()
        self.oscillating_edges.clear()
        self.navigation_positions.clear()
        self.blocked_transition_history.clear()
        self.frontier_visits.clear()
        self.navigation_plan = {"mode": "reactive", "keys": None, "route": ()}

    def _remember_position(self, point, *, visit=False):
        point = tuple(map(float, point))
        if not self.navigation_positions or dist(self.navigation_positions[-1], point) >= 2:
            self.navigation_positions.append(point)
        cell = self._position_cell(point)
        if cell not in self.navigation_graph:
            self.navigation_graph.add_node(cell, position=point, observed=True, visits=0)
        else:
            self.navigation_graph.nodes[cell].update(position=point, observed=True)
        if visit:
            self.navigation_graph.nodes[cell]["visits"] = \
                int(self.navigation_graph.nodes[cell].get("visits", 0)) + 1
        return cell

    def _graph_edge_cost(self, source, destination, edge):
        if not edge.get("traversable"):
            return None
        controls = edge.get("control_costs", {})
        accepted = set(self._movement_controls())
        available = [(keys, cost) for keys, cost in controls.items()
            if keys in accepted and
            self.blocked.get((source, keys), 0.0) <= self.now and
            self.oscillating_edges.get((source, keys), 0.0) <= self.now]
        if not available:
            return None
        base = max(.001, min(float(cost) for _, cost in available))
        destination_data = self.navigation_graph.nodes[destination]
        visits = max(0, int(destination_data.get("visits", 0)))
        active_blocked = getattr(self, "_obstacle_pressure", {}).get(destination, 0)
        # The edge remains a confirmed traversable control; penalize repeatedly
        # visited or obstacle-constrained cells while leaving blocked controls
        # unavailable to A* through the traversable predicate above.
        revisit_cost = base * .35 * np.log1p(visits)
        obstacle_pressure = base * min(.6, .15 * active_blocked)
        return base + float(revisit_cost) + obstacle_pressure

    def _prepare_obstacle_pressure(self):
        pressure = {}
        for (node, keys), state in self.direction_states.items():
            if state == "blocked" and self.blocked.get((node, keys), 0.0) > self.now:
                pressure[node] = pressure.get(node, 0) + 1
        for region in self.environment_regions:
            bbox = region.get("bbox") if isinstance(region, dict) else None
            if not isinstance(bbox, (tuple, list)) or len(bbox) != 4:
                continue
            left, top, width, height = map(float, bbox)
            margin = max(2.0, .5 * float(self.navigation_cell_size or 12.0))
            right, bottom = left + width, top + height
            for node, data in self.navigation_graph.nodes(data=True):
                point = data.get("position")
                if point is None:
                    continue
                x, y = map(float, point)
                if left - margin <= x <= right + margin and \
                        top - margin <= y <= bottom + margin:
                    pressure[node] = pressure.get(node, 0) + 1
        self._obstacle_pressure = pressure

    def _adapt_navigation_resolution(self, displacement):
        distance = hypot(*displacement)
        if distance < 2:
            return
        self.movement_lengths.append(distance)
        cell_size = max(6.0, min(28.0, float(np.median(self.movement_lengths)) * .8))
        previous = self.navigation_cell_size
        if previous is None or abs(previous - cell_size) >= max(2.0, previous * .15):
            self.navigation_cell_size = cell_size
            if self.navigation_graph_active or self.navigation_graph:
                self._rebuild_navigation_graph()
            else:
                self._reindex_reactive_navigation()

    def _reindex_reactive_navigation(self):
        self.blocked = {self._edge_key(row["origin"], row["keys"]): row["expires"]
            for row in self.blocked_transition_history if row["expires"] > self.now}
        self.direction_states = {self._edge_key(row["from_position"], row["keys"]): "traversable"
            for row in self.movement_transitions}
        self.direction_states.update(dict.fromkeys(self.blocked, "blocked"))

    def _add_graph_transition(self, origin, destination, keys, cost, at):
        source = self._remember_position(origin)
        target = self._remember_position(destination, visit=True)
        keys = tuple(sorted(keys))
        self.direction_states[(source, keys)] = "traversable"
        self.blocked.pop((source, keys), None)
        if source == target:
            return
        edge = self.navigation_graph.get_edge_data(source, target)
        control_costs = (dict(edge.get("control_costs", {}))
            if edge and edge.get("traversable") else {})
        blocked_controls = set(edge.get("blocked_controls", ())) if edge else set()
        blocked_controls.discard(keys)
        old_cost = control_costs.get(keys)
        control_costs[keys] = (float(cost) if old_cost is None else
            .65 * float(old_cost) + .35 * float(cost))
        self.navigation_graph.add_edge(source, target, traversable=True,
            controls=set(control_costs), control_costs=control_costs,
            blocked_controls=blocked_controls,
            cost=min(control_costs.values()), observations=(
                int(edge.get("observations", 0)) + 1 if edge else 1), last_seen=at)

    def _add_graph_blocked_transition(self, origin, attempted_destination, keys,
                                      cost, at, expires):
        source = self._remember_position(origin)
        attempted_destination = tuple(map(float, attempted_destination))
        destination = self._position_cell(attempted_destination)
        if destination not in self.navigation_graph:
            self.navigation_graph.add_node(destination,
                position=attempted_destination, observed=False)
        keys = tuple(sorted(keys))
        self.direction_states[(source, keys)] = "blocked"
        self.blocked[(source, keys)] = expires
        if source != destination:
            edge = self.navigation_graph.get_edge_data(source, destination)
            control_costs = (dict(edge.get("control_costs", {}))
                if edge and edge.get("traversable") else {})
            control_costs.pop(keys, None)
            blocked_controls = set(edge.get("blocked_controls", ())) if edge else set()
            blocked_controls.add(keys)
            self.navigation_graph.add_edge(source, destination,
                traversable=bool(control_costs), controls=set(control_costs),
                control_costs=control_costs, blocked_controls=blocked_controls,
                cost=min(control_costs.values()) if control_costs else float(cost),
                observations=int(edge.get("observations", 0)) if edge else 1,
                last_seen=at)

    def _rebuild_navigation_graph(self):
        old_positions = {node: data.get("position") for node, data in
                         self.navigation_graph.nodes(data=True)}
        remapped_node_visits = {}
        remapped_node_position_totals = {}
        remapped_node_observed = {}
        for node, data in self.navigation_graph.nodes(data=True):
            point = data.get("position")
            if point is None:
                continue
            mapped = self._position_cell(point)
            visits = max(0, int(data.get("visits", 0)))
            remapped_node_visits[mapped] = remapped_node_visits.get(mapped, 0) + visits
            remapped_node_observed[mapped] = (remapped_node_observed.get(mapped, False) or
                bool(data.get("observed", False)))
            position_total = remapped_node_position_totals.setdefault(mapped, [0.0, 0.0, 0])
            position_total[0] += float(point[0]) * max(1, visits)
            position_total[1] += float(point[1]) * max(1, visits)
            position_total[2] += max(1, visits)
        remapped_visits = {}
        for (node, keys), visits in self.frontier_visits.items():
            point = old_positions.get(node)
            if point is not None:
                mapped = (self._position_cell(point), keys)
                remapped_visits[mapped] = remapped_visits.get(mapped, 0) + visits
        self.frontier_visits = remapped_visits
        self.navigation_graph = nx.DiGraph()
        self.direction_states = {}
        self.blocked = {}
        for point in self.navigation_positions:
            self.navigation_graph.add_node(self._position_cell(point),
                                           position=tuple(point), observed=True)
        history = [(float(row["at"]), 0, row) for row in self.movement_transitions]
        history.extend((float(row["at"]), 1, row) for row in
            self.blocked_transition_history if float(row["expires"]) > self.now)
        for _at, kind, row in sorted(history, key=lambda item: (item[0], item[1])):
            if kind == 0:
                row["from"] = self._position_cell(row["from_position"])
                row["to"] = self._position_cell(row["to_position"])
                self._add_graph_transition(row["from_position"], row["to_position"],
                    row["keys"], row.get("cost", .25), row["at"])
            else:
                self._add_graph_blocked_transition(row["origin"],
                    row["attempted_destination"], row["keys"], row["cost"],
                    row["at"], row["expires"])
        for cell, visits in remapped_node_visits.items():
            position_total = remapped_node_position_totals[cell]
            point = (position_total[0] / position_total[2],
                     position_total[1] / position_total[2])
            if cell not in self.navigation_graph:
                self.navigation_graph.add_node(cell, position=point,
                    observed=remapped_node_observed.get(cell, False), visits=visits)
            else:
                node = self.navigation_graph.nodes[cell]
                node["visits"] = max(int(node.get("visits", 0)), visits)
                node["observed"] = bool(node.get("observed", False) or
                    remapped_node_observed.get(cell, False))
        self.oscillating_edges.clear()
        self._mark_repeated_cycles()

    def _mark_repeated_cycles(self):
        """Mark repeated closed transitions after an observed lack of progress."""
        if not any(failures > 0 for failures in self.target_failures.values()):
            return
        rows = list(self.movement_transitions)
        for length in range(2, min(6, len(rows) // 2) + 1):
            repeated = rows[-2 * length:]
            first, second = repeated[:length], repeated[length:]
            target_ids = first[0].get("target_ids", ())
            if (not target_ids or not any(target_id in self.target_failures
                    for target_id in target_ids) or any(
                    row.get("target_ids", ()) != target_ids for row in repeated)):
                continue
            if not all((a["from"], a["to"], tuple(a["keys"])) ==
                       (b["from"], b["to"], tuple(b["keys"]))
                       for a, b in zip(first, second)):
                continue
            if (first[0]["from"] != first[-1]["to"] or any(
                    a["to"] != b["from"] for a, b in zip(first, first[1:]))):
                continue
            for row in first:
                self.oscillating_edges[(row["from"], tuple(row["keys"]))] = \
                    self.now + 4.0

    def direction_status(self, point, keys):
        """Return traversable, blocked, or unexplored for a local control edge."""
        keys = tuple(sorted(keys))
        if keys not in set(self._movement_controls()):
            return "unexplored"
        edge = self._edge_key(point, keys)
        if self.blocked.get(edge, 0.0) > self.now:
            return "blocked"
        if self.oscillating_edges.get(edge, 0.0) > self.now:
            return "blocked"
        state = self.direction_states.get(edge, "unexplored")
        return "unexplored" if state == "blocked" else state

    def _movement_controls(self):
        rows = self.strategy["controls"]["movement"] if self.strategy else ()
        return tuple(dict.fromkeys((row["key"],) for row in rows if row.get("key")))

    def _edge_keys(self, source, destination):
        edge = self.navigation_graph.get_edge_data(source, destination, {})
        costs = edge.get("control_costs", {})
        accepted = set(self._movement_controls())
        available = {keys: cost for keys, cost in costs.items()
            if keys in accepted and
            self.blocked.get((source, keys), 0.0) <= self.now and
            self.oscillating_edges.get((source, keys), 0.0) <= self.now}
        return min(available, key=available.get) if available else None

    def _astar_to_target(self, target, behaviour="collect"):
        if not self.navigation_graph:
            return None
        source = self._remember_position(self.player.point)
        if source not in self.navigation_graph:
            return None
        cell_size = self.navigation_cell_size or max(12.0, min(self.viewport) * .08)
        target_radius = self.player.size * .5 if behaviour != "avoid" else 0.0
        close_radius = max(4.0, cell_size * .25)
        goals = [(node, data.get("position")) for node, data in
            self.navigation_graph.nodes(data=True) if data.get("observed") and
            data.get("position") is not None and
            (self._geometry_distance_for_observation(
                data["position"], target, target_radius) <= close_radius
             if behaviour != "avoid" else
             self._geometry_distance_for_observation(data["position"], target) >=
                self._geometry_distance_for_observation(self.player.point, target) +
                max(8.0, self.navigation_cell_size or 12.0) * .5)]
        if behaviour == "avoid" and not goals:
            observed = [(node, data.get("position")) for node, data in
                self.navigation_graph.nodes(data=True) if data.get("observed") and
                data.get("position") is not None]
            goals = sorted(observed, key=lambda row: self._geometry_distance_for_observation(
                row[1], target), reverse=True)[:1]
        if source in {node for node, _point in goals}:
            return [source]
        if not goals:
            return None
        costs = [float(data.get("cost", .25)) for _, _, data in
            self.navigation_graph.edges(data=True) if data.get("traversable")]
        if not costs:
            return None
        max_cells_per_edge = max(1.0, max(
            hypot(a[0] - b[0], a[1] - b[1])
            for a, b, data in self.navigation_graph.edges(data=True)
            if data.get("traversable")))
        minimum_step_cost = min(costs) / max_cells_per_edge

        def heuristic(node, goal):
            return hypot(node[0] - goal[0], node[1] - goal[1]) * minimum_step_cost

        ranked = []
        self._prepare_obstacle_pressure()
        for goal, point in goals:
            try:
                route = nx.astar_path(self.navigation_graph, source, goal,
                    heuristic=heuristic, weight=lambda _u, _v, edge:
                        self._graph_edge_cost(_u, _v, edge))
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                continue
            route_cost = sum(float(self._graph_edge_cost(a, b,
                self.navigation_graph[a][b]))
                             for a, b in zip(route, route[1:]))
            remaining = self._geometry_distance_for_observation(point, target, target_radius)
            objective_cost = (-remaining if behaviour == "avoid" else remaining)
            ranked.append((route_cost + objective_cost / self._movement_speed(), route))
        return min(ranked, key=lambda row: row[0])[1] if ranked else None

    def _movement_speed(self):
        samples = [hypot(*row.get("displacement", (0, 0))) /
            max(.05, float(row.get("cost", .25))) for row in self.movement_transitions]
        return max(1.0, float(np.median(samples)) if samples else
            max(6.0, min(self.viewport) * .033) / .25)

    def _frontier_plan(self, target, behaviour="collect"):
        source = self._remember_position(self.player.point)
        if source not in self.navigation_graph:
            return {"mode": "frontier", "keys": None, "route": (), "frontier": source}
        controls = self._movement_controls()
        self._prepare_obstacle_pressure()
        distances, paths = nx.single_source_dijkstra(self.navigation_graph, source,
            weight=lambda _u, _v, edge: self._graph_edge_cost(_u, _v, edge))
        candidates = []
        min_cost = min((float(edge.get("cost", .25)) for _, _, edge in
            self.navigation_graph.edges(data=True) if edge.get("traversable")), default=.25)
        for node, data in self.navigation_graph.nodes(data=True):
            if not data.get("observed"):
                continue
            unexplored = tuple(keys for keys in controls
                if self.direction_status(data.get("position", self.player.point), keys) ==
                "unexplored")
            if not unexplored:
                continue
            if node not in distances:
                continue
            route = paths[node]
            travel_cost = distances[node]
            point = data.get("position", self.player.point)
            distance = self._geometry_distance_for_observation(point, target,
                self.player.size * .5 if behaviour != "avoid" else 0.0)
            proximity_cost = (distance if behaviour != "avoid" else -distance) / self._movement_speed()
            visits = sum(count for (visited_node, _keys), count in self.frontier_visits.items()
                         if visited_node == node)
            history_cost = visits * max(.1, min_cost)
            candidates.append((travel_cost + .55 * proximity_cost + history_cost,
                               route, node, unexplored))
        if not candidates:
            return {"mode": "frontier", "keys": None, "route": (source,),
                    "frontier": source}
        _, route, frontier, unexplored = min(candidates, key=lambda row: row[0])
        if len(route) > 1:
            keys = self._edge_keys(route[0], route[1])
            return {"mode": "frontier", "keys": keys, "route": tuple(route),
                    "frontier": frontier}
        vector = self._geometry_vector_for_observation(self.player.point, target)
        if behaviour == "avoid":
            vector = tuple(-value for value in vector)
        ranked = []
        for keys in unexplored:
            direction = self._expected_direction(keys)
            alignment = (sum(a * b for a, b in zip(direction, vector)) /
                max(1e-6, hypot(*direction) * hypot(*vector))) if hypot(*vector) else 0.0
            ranked.append((alignment - .2 * self.frontier_visits.get((frontier, keys), 0), keys))
        selected = max(ranked, key=lambda row: row[0])[1] if ranked else None
        return {"mode": "frontier", "keys": selected, "route": tuple(route),
                "frontier": frontier}

    def _navigation_coordinates_stable(self):
        return (self.environment_displacement is not None and
            self.environment_motion_confidence >= .08 and
            hypot(*self.environment_displacement) < 2)

    def navigation_decision(self, targets, prediction_horizon=None):
        """Select reactive, A*, or frontier control from observed navigation evidence."""
        stable = self._navigation_coordinates_stable()
        if not stable and (self.navigation_graph or self.blocked or self.movement_transitions):
            self._reset_navigation()
        if (not self.graph_recovery_enabled or not targets or self.player is None or
                self.player.confidence < DESCRIPTOR_CONFIDENCE_MIN or not stable or not self.movement_transitions or
                targets[0][2].confidence < DESCRIPTOR_CONFIDENCE_MIN):
            self.navigation_plan = {"mode": "reactive", "keys": None, "route": ()}
            return self.navigation_plan
        if prediction_horizon is None:
            prediction_horizon = self.expected_action_horizon()
        targets = tuple((*row[:2], self._predict_target_for_observation(row[2],
            prediction_horizon), *row[3:])
                        for row in targets)
        kind, descriptor, target = targets[0][:3]
        identity = _target_identity(kind, descriptor, target)
        vector = tuple(value * (-1 if kind == "avoid" else 1)
            for value in self._geometry_vector_for_observation(self.player.point, target))
        if kind not in {"approach", "collect", "avoid", "attack", "interact"}:
            self.navigation_plan = {"mode": "reactive", "keys": None, "route": ()}
            return self.navigation_plan
        directions = [(sum(a * b for a, b in zip(direction, vector)) /
                       max(1e-6, hypot(*vector) * hypot(*direction)), keys)
                      for keys in self._movement_controls()
                      if (direction := self._expected_direction(keys))]
        alignment, keys = max(directions, default=(-1.0, ()), key=lambda row: row[0])
        direct_blocked = alignment >= .5 and self._edge_blocked(self.player.point, keys)
        stagnant = self.target_failures.get(identity, 0) >= NAVIGATION_RECOVERY_FAILURES
        plan = {"mode": "reactive", "keys": None, "route": (), "target": identity}
        if direct_blocked or stagnant:
            if not self.navigation_graph_active:
                self.navigation_graph_active = True
                if not self.navigation_graph:
                    blocked_edges = dict(self.blocked)
                    self._rebuild_navigation_graph()
                    now_blocked = {edge: expiry for edge, expiry in blocked_edges.items()
                        if expiry > self.now}
                    self.blocked.update(now_blocked)
                    self.direction_states.update(dict.fromkeys(now_blocked, "blocked"))
            route = self._astar_to_target(target, kind)
            if route and len(route) > 1:
                plan = {"mode": "astar", "keys": self._edge_keys(route[0], route[1]),
                    "route": tuple(route), "target": identity}
            else:
                plan = {**self._frontier_plan(target, kind), "target": identity}
        self.navigation_plan = plan
        return plan

    @staticmethod
    def _predict_target(target, seconds, viewport=None):
        point = target.predicted_point(seconds)
        width, height = viewport or (None, None)
        if width is not None and height is not None:
            point = (max(0.0, min(float(max(1, width) - 1), point[0])),
                     max(0.0, min(float(max(1, height) - 1), point[1])))
        forecast_uncertainty = target.forecast_uncertainty(seconds)
        confidence = max(0.0, min(float(target.confidence), float(target.confidence) *
            np.exp(-forecast_uncertainty / max(48.0, target.size * 3.0))))
        anchor = target.filtered_point or target.point
        delta = (point[0] - anchor[0], point[1] - anchor[1])
        bbox = None
        if target.bbox is not None:
            left, top, box_width, box_height = target.bbox
            predicted_left, predicted_top = left + delta[0], top + delta[1]
            if width is not None and height is not None:
                clipped_left = max(0.0, min(float(width), predicted_left))
                clipped_top = max(0.0, min(float(height), predicted_top))
                clipped_right = max(clipped_left, min(float(width),
                    predicted_left + box_width))
                clipped_bottom = max(clipped_top, min(float(height),
                    predicted_top + box_height))
                if clipped_right > clipped_left and clipped_bottom > clipped_top:
                    bbox = (int(round(clipped_left)), int(round(clipped_top)),
                        int(round(clipped_right - clipped_left)),
                        int(round(clipped_bottom - clipped_top)))
                    point = (max(float(bbox[0]), min(float(bbox[0] + bbox[2] - 1),
                                point[0])),
                             max(float(bbox[1]), min(float(bbox[1] + bbox[3] - 1),
                                point[1])))
            else:
                bbox = (int(round(predicted_left)), int(round(predicted_top)),
                    *target.bbox[2:])
        return replace(target, point=point, bbox=bbox, confidence=float(confidence))

    def _predict_target_for_observation(self, target, seconds):
        if not self.advanced_prediction:
            return target
        key = (id(target), float(seconds), tuple(self.viewport))
        predicted = self._predicted_target_cache.get(key)
        if predicted is None:
            predicted = self._predict_target(target, seconds, self.viewport)
            self._predicted_target_cache[key] = predicted
        return predicted

    @staticmethod
    def _geometry_distance(point, target, actor_radius=0.0):
        """Distance to the detected target region, with optional actor footprint."""
        if target.bbox is None:
            return max(0.0, dist(point, target.point) - max(0.0, actor_radius) -
                max(0.0, target.size) * .5)
        left, top, width, height = target.bbox
        dx = max(left - point[0], 0.0, point[0] - (left + width))
        dy = max(top - point[1], 0.0, point[1] - (top + height))
        return max(0.0, hypot(dx, dy) - max(0.0, actor_radius))

    @staticmethod
    def _geometry_vector(point, target):
        """Vector from a point to the nearest point on an occupied region."""
        if target.bbox is None:
            return target.point[0] - point[0], target.point[1] - point[1]
        left, top, width, height = target.bbox
        nearest = (min(max(point[0], left), left + width),
            min(max(point[1], top), top + height))
        if nearest == tuple(point):
            nearest = target.point
        return nearest[0] - point[0], nearest[1] - point[1]

    def _geometry_measurements(self, point, target):
        point = tuple(float(value) for value in point)
        key = (id(target), point)
        measurements = self._spatial_pair_cache.get(key)
        if measurements is None:
            if target.bbox is None:
                raw_distance = dist(point, target.point)
                distance = max(0.0, raw_distance - max(0.0, target.size) * .5)
            else:
                left, top, width, height = target.bbox
                dx = max(left - point[0], 0.0, point[0] - (left + width))
                dy = max(top - point[1], 0.0, point[1] - (top + height))
                raw_distance = hypot(dx, dy)
                distance = max(0.0, raw_distance)
            measurements = (distance, self._geometry_vector(point, target), raw_distance)
            self._spatial_pair_cache[key] = measurements
        return measurements

    def _geometry_distance_for_observation(self, point, target, actor_radius=0.0):
        _distance, _vector, raw_distance = self._geometry_measurements(point, target)
        if target.bbox is None:
            return max(0.0, raw_distance - max(0.0, float(actor_radius)) -
                max(0.0, target.size) * .5)
        return max(0.0, raw_distance - max(0.0, float(actor_radius)))

    def _geometry_vector_for_observation(self, point, target):
        _distance, vector, _raw_distance = self._geometry_measurements(point, target)
        return vector

    def _relative_position_for_observation(self, point, target):
        point = tuple(float(value) for value in point)
        key = (id(target), point)
        relative = self._relative_position_cache.get(key)
        if relative is None:
            relative = (target.point[0] - point[0], target.point[1] - point[1])
            self._relative_position_cache[key] = relative
        return relative

    def expected_action_horizon(self, step=None):
        """Estimate observation-to-action time from duration, execution and dispatch."""
        try:
            requested = max(0.0, float((step or {}).get("duration_ms", 0)) / 1000.0)
        except (TypeError, ValueError):
            requested = 0.0
        return max(requested, self.action_duration_estimate) + \
            PREDICTION_DISPATCH_ALLOWANCE_S

    def _edge_key(self, point, keys):
        return self._position_cell(point), tuple(sorted(keys))

    def _edge_blocked(self, point, keys):
        edge = self._edge_key(point, keys)
        blocked_until = self.blocked.get(edge, 0.0)
        oscillating_until = self.oscillating_edges.get(edge, 0.0)
        return max(blocked_until, oscillating_until) > self.now

    def _target_direct_blocked(self, target, origin):
        vector = self._geometry_vector_for_observation(origin, target[2])
        if target[0] == "avoid":
            vector = (-vector[0], -vector[1])
        magnitude = hypot(*vector)
        if magnitude < 1:
            return False
        candidates = []
        for row in self.strategy["controls"]["movement"]:
            direction = DIRECTION[row["direction"]]
            alignment = sum(a * b for a, b in zip(direction, vector)) / magnitude
            candidates.append((alignment, (row["key"],)))
        alignment, keys = max(candidates, default=(-1.0, ()), key=lambda row: row[0])
        return alignment >= .7 and bool(keys) and self._edge_blocked(origin, keys)

    def _record_transition(self, move, destination):
        if move.validated_displacement is not None:
            self._adapt_navigation_resolution(move.validated_displacement)
        source = self._position_cell(move.origin)
        destination_cell = self._position_cell(destination)
        keys = tuple(sorted(move.keys))
        self.direction_states[(source, keys)] = "traversable"
        self.blocked.pop((source, keys), None)
        self.blocked_transition_history = deque((row for row in
            self.blocked_transition_history if not (tuple(sorted(row["keys"])) == keys and
            self._position_cell(row["origin"]) == source)), maxlen=128)
        for _source, blocked_destination, edge in tuple(
                self.navigation_graph.out_edges(source, data=True)):
            blocked_controls = set(edge.get("blocked_controls", ()))
            if keys not in blocked_controls:
                continue
            blocked_controls.discard(keys)
            controls = dict(edge.get("control_costs", {}))
            if not blocked_controls and not controls:
                self.navigation_graph.remove_edge(source, blocked_destination)
            else:
                self.navigation_graph.edges[source, blocked_destination].update(
                    blocked_controls=blocked_controls,
                    traversable=bool(controls))
        if source == destination_cell:
            return
        cost = max(.05, self.now - move.started)
        target_ids = tuple(_target_identity(row[0], row[1], row[2]) for row in move.targets)
        self.movement_transitions.append({"from": source, "to": destination_cell,
            "from_position": tuple(move.origin), "to_position": tuple(destination),
            "keys": keys, "displacement": tuple(b - a for a, b in
                zip(move.origin, destination)), "cost": cost,
            "action_id": move.action_id, "target_ids": target_ids, "at": self.now})
        if self.navigation_graph_active or self.navigation_graph:
            self._add_graph_transition(move.origin, destination, keys, cost, self.now)
            self._mark_repeated_cycles()

    def _record_blocked_transition(self, move):
        direction = self._expected_direction(move.keys)
        magnitude = hypot(*direction)
        if magnitude <= 1e-9:
            return
        effect = self.effects.get(move.keys)
        step_length = (hypot(*effect) if effect is not None else
            max(8.0, min(self.viewport) * .033))
        attempted = tuple(move.origin[index] + direction[index] / magnitude * step_length
                          for index in (0, 1))
        cost = max(.05, self.now - move.started)
        row = {"origin": tuple(move.origin), "attempted_destination": attempted,
            "keys": tuple(sorted(move.keys)), "cost": cost, "at": self.now,
            "expires": self.now + BLOCKED_EDGE_TTL_S}
        self.blocked_transition_history.append(row)
        if not self.navigation_graph_active:
            edge = self._edge_key(move.origin, row["keys"])
            self.direction_states[edge] = "blocked"
            self.blocked[edge] = row["expires"]
            return
        width, height = self.viewport
        if width > 1 and height > 1:
            graph_destination = (
                max(0.0, min(float(width - 1), attempted[0])),
                max(0.0, min(float(height - 1), attempted[1])))
            graph_origin = (
                max(0.0, min(float(width - 1), move.origin[0])),
                max(0.0, min(float(height - 1), move.origin[1])))
        else:
            graph_origin, graph_destination = move.origin, attempted
        self._add_graph_blocked_transition(graph_origin, graph_destination, row["keys"],
            cost, self.now, row["expires"])

    @staticmethod
    def _valid_measurement_feedback(measurements):
        if not isinstance(measurements, dict):
            return False

        def finite_number(value, *, allow_none=False):
            if allow_none and value is None:
                return True
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                return False
            try:
                return isfinite(float(value))
            except (OverflowError, TypeError, ValueError):
                return False

        timestamp = measurements.get("source_timestamp_s",
            measurements.get("measurement_source_timestamp_s"))
        if not finite_number(timestamp, allow_none=True):
            return False
        if any(not finite_number(measurements.get(field), allow_none=True)
                for field in ("reward", "score_delta")):
            return False
        rows = measurements.get("indicator_values", ())
        if not isinstance(rows, (list, tuple)) or any(
                not isinstance(row, dict) or not isinstance(row.get("name"), str) or
                not row["name"].strip() or not finite_number(row.get("value"),
                    allow_none=True) for row in rows):
            return False
        for field in ("indicator_changes", "resource_indicator_changes"):
            changes = measurements.get(field, {})
            if not isinstance(changes, dict) or any(not isinstance(name, str) or
                    not name.strip() or not finite_number(value) for name, value in
                    changes.items()):
                return False
        global_ids = measurements.get("attributed_action_ids", ())
        if not isinstance(global_ids, (list, tuple, set)) or any(
                not isinstance(action_id, (str, int)) or isinstance(action_id, bool)
                or (isinstance(action_id, str) and not action_id.strip())
                for action_id in global_ids):
            return False
        specific = measurements.get("attributed_action_ids_by_indicator", {})
        if not isinstance(specific, dict) or any(not isinstance(name, str) or
                not name.strip() or not isinstance(action_ids, (list, tuple, set)) or
                any(not isinstance(action_id, (str, int)) or isinstance(action_id, bool)
                    or (isinstance(action_id, str) and not action_id.strip())
                    for action_id in action_ids)
                for name, action_ids in specific.items()):
            return False
        if not isinstance(measurements.get("shared_action_attribution", False), bool):
            return False
        if measurements.get("attribution_scope") is not None and not isinstance(
                measurements["attribution_scope"], str):
            return False
        interval = measurements.get("measurement_interval_s")
        if interval is not None and (not isinstance(interval, (list, tuple)) or
                len(interval) != 2 or not all(finite_number(value) for value in interval)):
            return False
        intervals = measurements.get("indicator_measurement_intervals", {})
        return (isinstance(intervals, dict) and not any(
            not isinstance(name, str) or not name.strip() or
            not isinstance(interval, (list, tuple)) or len(interval) != 2 or
            not all(finite_number(value) for value in interval)
            for name, interval in intervals.items()))

    def apply_measurement_feedback(self, measurements):
        """Attach validated, execution-attributed objective evidence to targets."""
        if not self._valid_measurement_feedback(measurements):
            return []
        source_timestamp = measurements.get("source_timestamp_s",
            measurements.get("measurement_source_timestamp_s"))
        expiry_now = float(source_timestamp) if source_timestamp is not None else self.now
        attributed_action_ids = tuple(dict.fromkeys(str(action_id) for action_id in
            measurements.get("attributed_action_ids", ()) or ()))
        action_ids_by_indicator = measurements.get(
            "attributed_action_ids_by_indicator", {}) or {}
        shared_attribution = (measurements.get("shared_action_attribution") is True or
            measurements.get("attribution_scope") == "shared")

        def indicator_action_ids(name):
            canonical = _canonical_indicator_identifier(name)
            matching = [ids for indicator, ids in action_ids_by_indicator.items()
                if _canonical_indicator_identifier(indicator) == canonical]
            if not matching:
                return attributed_action_ids if shared_attribution else ()
            return tuple(dict.fromkeys(str(action_id) for ids in matching for action_id in ids))

        self._expire_pending_achievement_confirmations(expiry_now)
        for row in measurements.get("indicator_values", ()) or ():
            if (isinstance(row, dict) and isinstance(row.get("name"), str) and
                    isinstance(row.get("value"), (int, float)) and
                    not isinstance(row.get("value"), bool) and isfinite(row["value"])):
                self.resource_measurement_values[_canonical_indicator_identifier(
                    row["name"])] = float(row["value"])
        indicator_changes = dict(measurements.get("indicator_changes") or {})
        uncertain = set(measurements.get("uncertain_indicator_semantics") or ())
        if uncertain:
            indicator_changes = {name: value for name, value in indicator_changes.items()
                if _canonical_indicator_identifier(name) not in uncertain}
        score_delta = measurements.get("score_delta")
        if score_delta is not None:
            indicator_changes = {name: value for name, value in indicator_changes.items()
                if _canonical_indicator_identifier(name) != "score"}
            indicator_changes["score"] = score_delta
        self.latest_indicator_changes = {}
        self.latest_indicator_progress_evidence = {}
        for indicator, value in indicator_changes.items():
            canonical = _canonical_indicator_identifier(indicator)
            if not canonical:
                continue
            self.latest_indicator_changes[canonical] = value
            self.latest_indicator_progress_evidence[canonical] = {
                "value": value, "timestamp_s": expiry_now,
                "action_ids": set(indicator_action_ids(canonical))}
        try:
            reward = float(measurements.get("reward") or 0)
        except (TypeError, ValueError):
            return []
        request_id = str(measurements.get("request_id") or "unknown")
        resource_changes = dict(measurements.get("resource_indicator_changes") or {})
        if not isfinite(reward):
            return []
        indicator_action_ids_all = tuple(dict.fromkeys(action_id
            for ids in action_ids_by_indicator.values() for action_id in ids))
        if shared_attribution:
            indicator_action_ids_all = tuple(dict.fromkeys((
                *indicator_action_ids_all, *attributed_action_ids)))
        measurement_action_ids = indicator_action_ids_all
        resource_action_ids_by_indicator = {_canonical_indicator_identifier(name):
            indicator_action_ids(name) for name in resource_changes}
        indicator_intervals = {_canonical_indicator_identifier(name): value
            for name, value in (measurements.get("indicator_measurement_intervals") or {}).items()}
        self._record_resource_depletion(request_id, resource_changes,
            (), measurements.get("measurement_interval_s"),
            indicator_intervals,
            resource_action_ids_by_indicator)
        # A single observed resource delta can be evidence for only one distinct
        # collection event. If multiple target/action pairs could explain it,
        # leave each outcome pending until stronger evidence arrives.
        resource_event_owners = {}
        outcome_associations = self.strategy.get("outcome_associations", ()) if self.strategy else ()
        for action_id in measurement_action_ids:
            for identity in self.action_targets.get(action_id, ()):
                kind, semantic, target_id = identity
                descriptor = self._identity_descriptor(identity)
                class_id = semantic if isinstance(semantic, str) else None
                evidence = self.pending_achievement_confirmations.get(identity, {}).get(
                    action_id, {})
                resource_names = (_target_resource_names(descriptor,
                    self.strategy.get("resource_associations", ()) if self.strategy else (), class_id=class_id)
                    if kind == "collect" else set())
                outcome_names_for_target = _target_outcome_names(
                    kind, descriptor, outcome_associations, class_id=class_id)
                names = resource_names | outcome_names_for_target
                for name in names:
                    indicator_ids = indicator_action_ids(name)
                    if action_id not in indicator_ids:
                        continue
                    observed_changes = []
                    if name in resource_names:
                        observed_changes.append(resource_changes)
                    if name in outcome_names_for_target:
                        observed_changes.append(indicator_changes)
                    expected = _target_outcome_directions(kind, descriptor,
                        outcome_associations, class_id=class_id).get(name)
                    if any(str(changed).strip().casefold() == name and
                            isinstance(value, (int, float)) and not isinstance(value, bool)
                            and ((changes is indicator_changes and
                                (value != 0 or expected == "maintain")) or
                                (changes is resource_changes and
                                    (value > 0 or evidence.get("target_disappeared_near"))))
                            for changes in observed_changes for changed, value in changes.items()):
                        resource_event_owners.setdefault(name, set()).add(
                            (identity, action_id))
        confirmed = []
        for action_id in measurement_action_ids:
            dedupe_key = (request_id, action_id)
            if dedupe_key in self.measurement_confirmed_actions:
                continue
            identities = self.action_targets.get(action_id, ())
            if not identities:
                continue
            self.measurement_confirmed_actions.add(dedupe_key)
            for identity in identities:
                kind, semantic, target_id = identity
                descriptor = self._identity_descriptor(identity)
                class_id = semantic if isinstance(semantic, str) else None
                evidence = self.pending_achievement_confirmations.get(identity, {}).get(
                    action_id, {})
                matching_names = _target_resource_names(descriptor,
                    self.strategy.get("resource_associations", ()) if self.strategy else (), class_id=class_id)
                outcome_names = _target_outcome_names(kind, descriptor, outcome_associations, class_id=class_id)
                outcome_directions = _target_outcome_directions(kind, descriptor,
                    outcome_associations, class_id=class_id)
                unique_resource_changes = {name: value for name, value in resource_changes.items()
                    if str(name).strip().casefold() in matching_names and
                    action_id in indicator_action_ids(name) and
                    len(resource_event_owners.get(str(name).strip().casefold(), ())) == 1 and
                    (identity, action_id) in resource_event_owners.get(
                        str(name).strip().casefold(), ())}
                use_action_count = max((len(indicator_action_ids(name)) for name in
                    matching_names), default=0)
                resource_use_estimate = (self._resource_use_estimates(descriptor,
                    unique_resource_changes, use_action_count, class_id=class_id)
                    if kind == "collect" and evidence.get("target_disappeared_near")
                    else [])
                resource_increased = (kind == "collect" and (
                    _target_resource_increased(descriptor, unique_resource_changes,
                        self.strategy.get("resource_associations", ()) if self.strategy else (), class_id=class_id) or
                    any(row["sufficient"] and row["exceeds_expected_use"]
                        for row in resource_use_estimate)))
                associated_changes = {name: value for name, value in indicator_changes.items()
                    if str(name).strip().casefold() in outcome_names and
                    isinstance(value, (int, float)) and not isinstance(value, bool) and
                    action_id in indicator_action_ids(name) and
                    len(resource_event_owners.get(str(name).strip().casefold(), ())) == 1 and
                    (identity, action_id) in resource_event_owners.get(
                        str(name).strip().casefold(), ())}
                outcome_changes = {name: value for name, value in associated_changes.items()
                    if (outcome_directions.get(str(name).strip().casefold()) == "increase" and
                        value > 0) or
                    (outcome_directions.get(str(name).strip().casefold()) == "decrease" and
                        value < 0) or
                    (outcome_directions.get(str(name).strip().casefold()) == "maintain" and
                        value == 0)}
                outcome_failed = bool(outcome_names) and any(
                    outcome_directions.get(str(name).strip().casefold()) == "increase" and value < 0
                    or outcome_directions.get(str(name).strip().casefold()) == "decrease" and value > 0
                    or outcome_directions.get(str(name).strip().casefold()) == "maintain" and value != 0
                    for name, value in associated_changes.items())
                gameplay_achievement = bool(outcome_changes)
                target_positive = resource_increased or gameplay_achievement or bool(
                    evidence.get("target_specific_positive"))
                if resource_increased and kind == "collect":
                    if evidence.get("target_disappeared_near"):
                        outcome = "collection_confirmed"
                        pending = self.pending_achievement_confirmations[identity]
                        pending.pop(action_id, None)
                        if not pending:
                            self.pending_achievement_confirmations.pop(identity, None)
                    else:
                        outcome = "resource_change_unconfirmed"
                        self._store_achievement_confirmation(identity, action_id,
                            {**evidence, "resource_increase": True,
                            "measurement_request_id": request_id,
                            "resource_indicator_changes": unique_resource_changes})
                elif gameplay_achievement:
                    outcome = "achievement_confirmed"
                    pending = self.pending_achievement_confirmations.get(identity, {})
                    pending.pop(action_id, None)
                    if not pending:
                        self.pending_achievement_confirmations.pop(identity, None)
                    self.resolved_targets.add(identity)
                    self.target_failures.pop(identity, None)
                    self.target_failure_positions.pop(identity, None)
                    if self.selected_target == identity:
                        self.selected_target = None
                        self.selected_target_point = None
                elif outcome_failed:
                    outcome = "gameplay_failure_confirmed"
                    self._record_action_outcome(action_id,
                        "gameplay_failure_confirmed", measurement=True)
                    failure_key = (request_id, identity)
                    if failure_key not in self.measurement_failed_targets:
                        self.measurement_failed_targets.add(failure_key)
                        self.target_failures[identity] = self.target_failures.get(identity, 0) + 1
                        self.target_failure_positions[identity] = (evidence.get("target_point") or
                            self.selected_target_point)
                elif evidence.get("visual_effect_observed"):
                    outcome = "effect_inconclusive"
                elif not target_positive:
                    outcome = "objective_measurement_unconfirmed"
                else:
                    outcome = "objective_progress_confirmed"
                if outcome in {"collection_confirmed", "achievement_confirmed",
                        "objective_progress_confirmed"}:
                    self.reliability[identity[:2]] = .85 * self.reliability.get(
                        identity[:2], .65) + .15
                elif outcome == "gameplay_failure_confirmed":
                    self.reliability[identity[:2]] = .85 * self.reliability.get(
                        identity[:2], .65)
                if outcome in {"collection_confirmed", "achievement_confirmed"} or (
                        target_positive and outcome == "objective_progress_confirmed"):
                    self.target_failures.pop(identity, None)
                    self.target_failure_positions.pop(identity, None)
                elif (kind == "collect" and outcome == "objective_measurement_unconfirmed" and
                        any(str(name).strip().casefold() in _target_resource_names(descriptor,
                            self.strategy.get("resource_associations", ())
                            if self.strategy else (), class_id=class_id) for name in resource_changes)):
                    failure_key = (request_id, identity)
                    if failure_key not in self.measurement_failed_targets:
                        self.measurement_failed_targets.add(failure_key)
                        self.target_failures[identity] = self.target_failures.get(identity, 0) + 1
                        self.target_failure_positions[identity] = (
                            evidence.get("target_point") or self.selected_target_point)
                row = {"behaviour": kind, "target_id": target_id,
                    "descriptor": descriptor, "class_id": class_id, "outcome": outcome,
                    "action_id": action_id,
                    "measurement_request_id": request_id,
                    "indicator_changes": indicator_changes,
                    "resource_indicator_changes": resource_changes,
                    "attributed_indicator_changes": associated_changes,
                    "attributed_resource_indicator_changes": unique_resource_changes,
                    "resource_use_estimate": resource_use_estimate,
                    "input_execution_confirmed": True,
                    "visual_effect_observed": bool(evidence.get("visual_effect_observed")),
                    "achievement_confirmed": outcome in {
                        "collection_confirmed", "achievement_confirmed"},
                    "effect_inconclusive": outcome == "effect_inconclusive",
                    "gameplay_failure_confirmed": outcome in {
                        "blocked_movement", "movement_away", "no_progress",
                        "gameplay_failure_confirmed"}}
                if outcome == "collection_confirmed":
                    self._record_action_outcome(action_id, "achievement_confirmed",
                        measurement=True)
                    self.resolved_targets.add(identity)
                    current_target = self._visible_objects_by_identity.get(
                        identity)
                    target_point = current_target.point if current_target is not None else None
                    target_point = target_point or evidence.get("target_point")
                    if target_point is not None:
                        self.resolved_target_points[identity] = target_point
                    if self.selected_target == identity:
                        self.selected_target = None
                        self.selected_target_point = None
                elif outcome == "achievement_confirmed":
                    if class_id and evidence.get("target_action_dispatched"):
                        record = self.detector.component_memory.get(target_id)
                        if record is not None:
                            record.setdefault("semantics", {}).setdefault(class_id, {}).update(
                                verified=True, verification_action_id=action_id)
                    self._record_action_outcome(action_id, "achievement_confirmed",
                        measurement=True)
                elif outcome not in {"gameplay_failure_confirmed"}:
                    self._record_action_outcome(action_id, "effect_inconclusive",
                        measurement=True)
                self._append_evidence({"outcome": outcome,
                    "action_id": action_id, "outcomes": [row]},
                    source_observation_id=measurements.get("source_observation_id"))
                confirmed.append(row)
        self._advance_behaviour_sequence()
        return confirmed

    def _learn_movement_dynamics(self, keys, displacement, duration_s, *, motion=None):
        """Update a small action-conditioned model from confirmed visual displacement."""
        duration_s = max(.03, float(duration_s))
        displacement = tuple(float(value) for value in displacement)
        previous_velocity = tuple(self.motion_state.get("velocity", (0.0, 0.0)))
        magnitude = hypot(*displacement)
        heading = (float(np.arctan2(displacement[1], displacement[0]))
            if magnitude >= 2.0 else self.motion_state.get("heading_rad"))
        prior_heading = self.motion_state.get("heading_rad")
        rotation = None
        if heading is not None and prior_heading is not None:
            rotation = (heading - prior_heading + np.pi) % (2 * np.pi) - np.pi
        if motion == "continuous":
            omega = (rotation / duration_s if rotation is not None else 0.0)
            origin = (0.0, 0.0)
            base, _ = self._integrate_continuous_trajectory(origin,
                previous_velocity, (0.0, 0.0), omega, duration_s)
            base_displacement = np.asarray(base[-1], dtype=float)
            basis = []
            for axis in ((1.0, 0.0), (0.0, 1.0)):
                path, _ = self._integrate_continuous_trajectory(origin,
                    previous_velocity, axis, omega, duration_s)
                basis.append(np.asarray(path[-1], dtype=float) - base_displacement)
            matrix = np.column_stack(basis)
            try:
                acceleration = tuple(float(value) for value in np.linalg.solve(
                    matrix, np.asarray(displacement, dtype=float) - base_displacement))
            except np.linalg.LinAlgError:
                acceleration = tuple(2.0 * (displacement[index] -
                    previous_velocity[index] * duration_s) / duration_s ** 2
                    for index in (0, 1))
            _, velocity = self._integrate_continuous_trajectory(origin,
                previous_velocity, acceleration, omega, duration_s)
        else:
            velocity = tuple(value / duration_s for value in displacement)
            acceleration = tuple((velocity[index] - previous_velocity[index]) / duration_s
                for index in (0, 1))
        prior_speed = hypot(*previous_velocity)
        speed = hypot(*velocity)
        momentum = (sum(a * b for a, b in zip(previous_velocity, velocity)) /
            max(1e-6, prior_speed * speed)) if prior_speed and speed else 0.0
        sample = {"duration_s": duration_s, "displacement": displacement,
            "previous_velocity": previous_velocity, "velocity": velocity,
            "acceleration": acceleration,
            "deceleration": max(0.0, prior_speed - speed) / duration_s,
            "momentum": float(max(-1.0, min(1.0, momentum))),
            "heading_rad": heading, "rotation_rad": rotation}
        self.movement_dynamics.setdefault(tuple(keys), deque(maxlen=32)).append(sample)
        self.motion_state = {"velocity": velocity, "heading_rad": heading,
            "coasting_acceleration": (acceleration if motion == "continuous" and not keys
                else self.motion_state.get("coasting_acceleration", (0.0, 0.0)))}
        return sample

    @staticmethod
    def _integrate_continuous_trajectory(origin, initial_velocity, acceleration,
                                         omega, duration_s):
        """Integrate the same acceleration and heading model used by learning."""
        position = [float(origin[0]), float(origin[1])]
        velocity = [float(initial_velocity[0]), float(initial_velocity[1])]
        points = []
        step_duration = duration_s / 4.0
        for _index in range(4):
            position = [position[index] + velocity[index] * step_duration +
                .5 * acceleration[index] * step_duration ** 2 for index in (0, 1)]
            velocity = [velocity[index] + acceleration[index] * step_duration
                for index in (0, 1)]
            angle = omega * step_duration
            cosine, sine = np.cos(angle), np.sin(angle)
            velocity = [cosine * velocity[0] - sine * velocity[1],
                sine * velocity[0] + cosine * velocity[1]]
            points.append(tuple(position))
        return tuple(points), tuple(velocity)

    def predict_action_trajectory(self, keys, duration_s, *, motion=None, origin=None):
        """Predict a short native-action trajectory from confirmed dynamics samples."""
        keys = tuple(keys)
        duration_s = max(.03, float(duration_s))
        origin = tuple(origin or (self.player.point if self.player else (0.0, 0.0)))
        samples = tuple(self.movement_dynamics.get(keys, ()))
        continuous = (motion or (self.strategy or {}).get("controls", {}).get("motion")) == \
            "continuous"
        if continuous:
            current_velocity = tuple(self.motion_state.get("velocity", (0.0, 0.0)))
            sample = (min(samples, key=lambda row: hypot(*(
                    row["previous_velocity"][index] - current_velocity[index]
                    for index in (0, 1))) / max(1.0, hypot(*current_velocity)) +
                    abs(row["duration_s"] - duration_s) / max(duration_s, .03))
                if samples else None)
            if sample is not None:
                acceleration = sample["acceleration"]
                omega = (sample["rotation_rad"] / sample["duration_s"]
                    if sample["rotation_rad"] is not None else 0.0)
            elif not keys:
                acceleration = self.motion_state.get("coasting_acceleration", (0.0, 0.0))
                omega = 0.0
            else:
                acceleration, omega = (0.0, 0.0), 0.0
            points, _ = self._integrate_continuous_trajectory(origin,
                current_velocity, acceleration, omega, duration_s)
            width, height = self.viewport
            return tuple((max(0.0, min(float(width - 1), point[0])),
                max(0.0, min(float(height - 1), point[1]))) for point in points)
        if samples:
            current_velocity = tuple(self.motion_state.get("velocity", (0.0, 0.0)))
            sample = min(samples, key=lambda row: hypot(*(
                row["previous_velocity"][index] - current_velocity[index]
                for index in (0, 1))) / max(1.0, hypot(*current_velocity)) +
                abs(row["duration_s"] - duration_s) / max(duration_s, .03))
            displacement = sample["displacement"]
        else:
            displacement = self.effects.get(keys)
            if displacement is None:
                scale = max(6.0, min(self.viewport) * .033)
                direction = self._expected_direction(keys)
                displacement = tuple(component * scale for component in direction)
        points = []
        width, height = self.viewport
        for index in range(1, 5):
            fraction = index / 4.0
            points.append((max(0.0, min(float(width - 1),
                origin[0] + displacement[0] * fraction)),
                max(0.0, min(float(height - 1),
                origin[1] + displacement[1] * fraction))))
        return tuple(points)

    def _action_trajectory(self, step, keys, duration_s, controls, origin):
        if self.strategy["player"]["mode"] == "cursor" and step.get("mouse_position"):
            destination = tuple(float(value) * size for value, size in
                zip(step["mouse_position"], self.viewport))
            return tuple(tuple(start + (finish - start) * index / 4.0
                for start, finish in zip(origin, destination)) for index in range(1, 5))
        if keys and self._edge_blocked(origin, keys):
            return (origin,)
        if keys or self.movement_dynamics.get(tuple(keys)):
            if not self.advanced_prediction:
                return self.predict_action_trajectory(keys, duration_s, motion="discrete",
                    origin=origin)
            motion = controls.get("motion") if self.movement_dynamics.get(tuple(keys)) else "discrete"
            return self.predict_action_trajectory(keys, duration_s, motion=motion, origin=origin)
        return (origin,)

    def evaluate(self, step, targets, navigation=None, prediction_horizon=None):
        """Return an executable step and its potential benefit from current pixels."""
        if prediction_horizon is None:
            prediction_horizon = self.expected_action_horizon(step)
        self.last_region_departure = False
        navigation = (self.navigation_decision(targets, prediction_horizon)
            if navigation is None else navigation)
        keys = self.movement_keys(step)
        if self.player is None:
            self.last_evaluated_targets = ()
            if self.strategy and self.strategy["shoot"] and self.strategy["controls"]["shoot"]["key"]:
                changed = dict(step)
                shoot = self.strategy["controls"]["shoot"]["key"]
                changed["keys"] = list(dict.fromkeys([*step.get("keys", ()), shoot]))
                return changed, .5, .8, ("shoot",)
            return step, 0.0, 0.0, ()
        if not self._current_localization(self.player):
            self.last_evaluated_targets = ()
            return step, 0.0, 0.0, ()
        origin = self.player.point
        controls = self.strategy["controls"]
        width, height = self.viewport
        duration_s = max(.03, float(step.get("duration_ms", 200)) / 1000.0)
        base_step = {**step, "keys": list(step.get("keys", ())),
            "mouse_buttons": list(step.get("mouse_buttons", ()))}
        base_trajectory = self._action_trajectory(base_step, keys, duration_s,
            controls, origin)
        evaluated = []
        for row in targets:
            kind, identity, target = row[:3]
            if not self._current_localization(target):
                continue
            priority = row[3] if len(row) > 3 else 1.0
            target = self._predict_target_for_observation(target, prediction_horizon)
            if target.confidence < .35:
                continue
            changed = {**base_step, "keys": list(base_step["keys"]),
                "mouse_buttons": list(base_step["mouse_buttons"])}
            trajectory = base_trajectory
            target_mouse_action = False
            action_bonus = 0.0

            def apply(binding, aim=None, *, target_specific=False):
                nonlocal trajectory, target_mouse_action, action_bonus
                if binding["key"] and binding["key"] not in changed["keys"]:
                    changed["keys"].append(binding["key"])
                if binding["mouse_button"] and (aim is not None or self.cursor is not None):
                    if target_specific:
                        changed["mouse_buttons"] = [binding["mouse_button"]]
                    elif binding["mouse_button"] not in changed["mouse_buttons"]:
                        changed["mouse_buttons"].append(binding["mouse_button"])
                    if aim is None:
                        changed["mouse_position"] = self.cursor
                if aim is not None:
                    changed["mouse_position"] = [aim[0] / width, aim[1] / height]
                    trajectory = self._action_trajectory(changed, keys, duration_s,
                        controls, origin)
                applied = bool(binding["key"] or (binding["mouse_button"] and
                    (aim is not None or self.cursor is not None)))
                if applied:
                    action_bonus += 1.0
                if aim is not None or target_specific and binding["mouse_button"]:
                    target_mouse_action = True
                return applied

            actor_radius = self.player.size * .5
            before = self._geometry_distance_for_observation(origin, target,
                actor_radius if kind in {"approach", "collect", "interact"} else 0.0)
            end = trajectory[-1]
            after = self._geometry_distance_for_observation(end, target,
                actor_radius if kind in {"approach", "collect", "interact"} else 0.0)
            movement_length = max(8, dist(origin, end))
            gain = (before - after) / movement_length
            if kind == "approach":
                if before > 0 and after <= 0:
                    gain += .85
                elif before <= 0 and after <= 0:
                    gain += .18
                elif before <= 0 < after:
                    gain -= .85 + min(1.0, after / movement_length)
            direct_blocked = self._target_direct_blocked(
                (kind, identity, target, priority), origin)
            movement_vector = self._expected_direction(keys)
            target_vector = self._relative_position_for_observation(origin, target)
            alignment = (sum(a * b for a, b in zip(movement_vector, target_vector)) /
                max(1e-6, hypot(*movement_vector) * hypot(*target_vector)))
            if direct_blocked and keys and abs(alignment) < .75:
                gain = max(gain, .25)
            if kind == "avoid":
                danger = 1 / (1 + before / (min(width, height) * .16))
                gain = (after - before) / movement_length * 1.7 * danger
            navigation_match = (kind in {"collect", "approach", "avoid"} and
                navigation.get("mode") in {"astar", "frontier"} and
                navigation.get("keys") is not None and keys == navigation["keys"] and
                navigation.get("target") == _target_identity(kind, identity, target))
            if navigation_match:
                gain = max(gain, .55)
            if (priority > 0 and kind == "interact" and
                    before <= max(14, (target.size + self.player.size) * .7)):
                binding = controls["interact"]
                applied = apply(binding, target.point if binding["mouse_button"] else None)
                if not target_mouse_action:
                    gain += float(applied)
            stage = self._active_behaviour_stage()
            stage_action = (stage.get("action_name") if stage is not None and
                self._guidance_matches(stage, kind, identity, target.semantic_class_id)
                else None)
            guidance_action = self._target_guidance(kind, identity, target).get("action_name")
            action_name = stage_action or target.semantic_action or guidance_action
            if self._stage_action_exhausted(kind, identity, action_name, target.semantic_class_id):
                action_name = None
            if action_name and priority > 0 and before <= max(24,
                    (target.size + self.player.size) * .8):
                binding = self._action_binding(action_name)
                if binding:
                    applied = apply(binding,
                        target.point if binding["mouse_button"] else None,
                        target_specific=True)
                    if not target_mouse_action:
                        gain += float(applied)
            attack_cursor = priority > 0 and kind == "attack" and controls["aim"] == "cursor"
            if attack_cursor:
                applied = apply(controls["attack"], target.point, target_specific=True)
                gain = float(applied)
            elif priority > 0 and kind == "attack" and (
                    controls["aim"] == "none" or gain > .25):
                gain += .7 * float(apply(controls["attack"]))
            if target_mouse_action and not attack_cursor:
                end = trajectory[-1]
                after = self._geometry_distance_for_observation(end, target,
                    actor_radius if kind in {"approach", "collect", "interact"} else 0.0)
                movement_length = max(8, dist(origin, end))
                gain = (before - after) / movement_length
                if kind == "approach":
                    if before > 0 and after <= 0:
                        gain += .85
                    elif before <= 0 and after <= 0:
                        gain += .18
                    elif before <= 0 < after:
                        gain -= .85 + min(1.0, after / movement_length)
                if kind == "avoid":
                    danger = 1 / (1 + before / (min(width, height) * .16))
                    gain = (after - before) / movement_length * 1.7 * danger
                if navigation_match:
                    gain = max(gain, .55)
                gain += action_bonus
            confidence = min(self.player.confidence, target.confidence)
            effectiveness = self.reliability.get(_target_identity(kind, identity, target)[:2], .7)
            target_score = priority * gain * confidence * effectiveness
            evaluated.append({"kind": kind, "identity": identity, "target": target,
                "priority": priority, "gain": gain, "score": target_score,
                "quality": priority * confidence * effectiveness,
                "navigation_match": navigation_match, "mouse_action": target_mouse_action,
                "step": changed, "trajectory": trajectory})

        mouse_candidates = [row for row in evaluated if row["mouse_action"]]
        selected_mouse = (max(mouse_candidates,
            key=lambda row: (row["score"], row["priority"]))
            if mouse_candidates and max(row["score"] for row in mouse_candidates) > 0 else None)
        selected_rows = [row for row in evaluated if not row["mouse_action"]]
        if selected_mouse is not None:
            selected_rows.append(selected_mouse)
        changed = ({**selected_mouse["step"],
            "keys": list(selected_mouse["step"]["keys"]),
            "mouse_buttons": list(selected_mouse["step"]["mouse_buttons"])}
            if selected_mouse is not None else {**base_step,
                "keys": list(base_step["keys"]),
                "mouse_buttons": list(base_step["mouse_buttons"])})
        for row in selected_rows:
            if row["mouse_action"]:
                continue
            for key in row["step"].get("keys", ()):
                if key not in changed["keys"]:
                    changed["keys"].append(key)
            for button in row["step"].get("mouse_buttons", ()):
                if button not in changed["mouse_buttons"]:
                    changed["mouse_buttons"].append(button)
        trajectory = selected_mouse["trajectory"] if selected_mouse is not None else base_trajectory
        scores = [row["score"] for row in selected_rows]
        weights = [max(row["quality"], .95) if row["navigation_match"] else row["quality"]
            for row in selected_rows]
        active = [row["kind"] for row in selected_rows if row["priority"] > 0 and
            (row["gain"] > .045 or row["navigation_match"])]
        contributing_targets = [(row["kind"], row["identity"], row["target"], row["priority"])
            for row in selected_rows if row["priority"] > 0 and
            (abs(row["gain"]) > .045 or row["navigation_match"])]
        if self.strategy["shoot"]:
            binding = controls["shoot"]
            if binding["key"] and binding["key"] not in changed["keys"]:
                changed["keys"].append(binding["key"])
                scores.append(.25)
                weights.append(.85)
                active.append("shoot")
            elif binding["mouse_button"] and self.cursor is not None:
                if binding["mouse_button"] not in changed["mouse_buttons"]:
                    changed["mouse_buttons"].append(binding["mouse_button"])
                scores.append(.25)
                weights.append(.85)
                active.append("shoot")
        region_departures = [row for row in selected_rows if row["kind"] == "approach" and
            row["priority"] >= .75 and row["gain"] < 0]
        higher_priority_progress = [row["priority"] for row in selected_rows
            if row["kind"] != "approach" and row["gain"] > .08]
        self.last_region_departure = bool(region_departures and not any(
            other_priority > approach["priority"]
            for approach in region_departures for other_priority in higher_priority_progress))
        unique_targets = {}
        for row in contributing_targets:
            unique_targets[_target_identity(row[0], row[1], row[2])] = row
        self.last_evaluated_targets = tuple(unique_targets.values())
        edge_blocked = bool(keys) and self._edge_blocked(origin, keys)
        return changed, sum(scores) - (1.25 if edge_blocked else 0), \
            max(weights, default=0), tuple(dict.fromkeys(active))

    def dispatched(self, step, strategies, action_id=None, targets=None,
                   named_action_names=()):
        direct_stage = step.get("stage_id")
        if not self.player or direct_stage:
            if not action_id:
                return False
            movement = self.movement_keys(step)
            has_input = bool(step.get("keys") or step.get("mouse_buttons") or
                step.get("mouse_position") is not None or step.get("wheel") or step.get("wait"))
            if movement or has_input:
                duration = max(.03, float(step.get("duration_ms", 200)) / 1000.0)
                self.action_intervals[str(action_id)] = (self.now, self.now + duration)
            if has_input or targets:
                self.unlocalized_action_ids.add(str(action_id))
            if targets:
                identities = tuple(_target_identity(row[0], row[1], row[2]) for row in targets
                    if not row[2].semantic_alternatives)
                self.action_targets[str(action_id)] = identities
                if not movement:
                    duration = max(.03, float(step.get("duration_ms", 200)) / 1000.0)
                    self.action_intervals[str(action_id)] = (self.now, self.now + duration)
            if not movement and not targets and not has_input:
                return False
        elif self.pending is not None:
            return False
        else:
            navigation = self.navigation_plan
            keys = self.movement_keys(step)
            route = navigation.get("route", ())
            current_cell = self._position_cell(self.player.point)
            frontier_probe = None
            if (navigation.get("mode") == "frontier" and navigation.get("keys") == keys and
                    navigation.get("frontier") == current_cell and len(route) <= 1):
                frontier_probe = current_cell, keys
            self.pending = Movement(self.movement_keys(step), self.player.point, self.now,
                tuple(targets) if targets is not None else self.targets(),
                self.player.confidence, self.player.point, strategies=strategies,
                action_id=action_id, frontier_probe=frontier_probe,
                player_component_id=self.player.component_id,
                stable_scene_at_dispatch=self._navigation_coordinates_stable(),
                requested_duration_s=max(.03, float(step.get("duration_ms", 200)) / 1000.0))
            if action_id:
                self.action_intervals[str(action_id)] = (self.now,
                    self.now + self.pending.requested_duration_s)
                self.action_targets[str(action_id)] = tuple(
                    _target_identity(row[0], row[1], row[2]) for row in self.pending.targets
                    if not row[2].semantic_alternatives)
        while len(self.action_intervals) > 128:
            expired = next((action_id for action_id in self.action_intervals
                if not any(str(action_id) in pending for pending in
                    self.pending_achievement_confirmations.values())), None)
            if expired is None:
                break
            self.action_intervals.pop(expired, None)
        while len(self.action_targets) > 128:
            expired = next((action_id for action_id in self.action_targets
                if not any(str(action_id) in pending for pending in
                    self.pending_achievement_confirmations.values())), None)
            if expired is None:
                break
            self.action_targets.pop(expired)
            self.action_intervals.pop(expired, None)
            self.unlocalized_action_ids.discard(expired)
            self.action_target_outcomes.pop(str(expired), None)
            self.measurement_confirmed_actions = {key for key in
                self.measurement_confirmed_actions if key[1] != expired}
        stage = self._active_behaviour_stage()
        target_rows = tuple(targets or ())
        if not direct_stage and self.pending is not None:
            target_rows = self.pending.targets
        if (stage is not None and (stage["id"] == direct_stage or
                any(self._guidance_matches(stage, row[0], row[1], row[2].semantic_class_id)
                    for row in target_rows))):
            state = self.behaviour_sequence_state[self.behaviour_sequence_index]
            action_matches_stage = (direct_stage == stage["id"] or not stage.get("action_name") or
                stage["action_name"] in named_action_names)
            if (state["state"] != "awaiting_verification" and
                    action_matches_stage and state["attempts"] < stage["max_attempts"]):
                state["state"] = "running"
                state["attempts"] += 1
                state["direct"] = direct_stage == stage["id"]
                state["last_action_id"] = str(action_id) if action_id else None
                state["attempt_started_at_s"] = self.now
                state["verification_deadline_s"] = None
                state["verification_request_id"] = None
                state["verification_received"] = False
                state["verification_outcome"] = None
                if action_id:
                    self.last_stage_action_id = str(action_id)
                self.behaviour_sequence_attempts[stage["id"]] = state["attempts"]
        return True
