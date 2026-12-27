"""Visual feedback and action scoring for persistent V8 instructions."""
from collections import deque
from dataclasses import dataclass
from math import dist, hypot, isfinite

import cv2
import numpy as np

from .perception import COLOURS, Detector, Object

DIRECTION = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}
CARDINAL = dict(zip(("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"), DIRECTION))
CARDINAL.update(zip(("a", "d", "w", "s"), DIRECTION))
BLOCKED_EDGE_TTL_S = 4.0


def _normalize(scores):
    low, high = min(scores.values()), max(scores.values())
    span = high - low
    return {arm: (value - low) / span if span > 1e-9 else 0.0
            for arm, value in scores.items()}


def combine_scores(ucb, behaviour, weight):
    if weight <= 0 or not behaviour:
        return max(ucb, key=ucb.get)
    ucb = _normalize(ucb)
    behaviour = _normalize(behaviour)
    return max(ucb, key=lambda arm: ucb[arm] + weight * behaviour[arm])


def _descriptor(row):
    return row["colour"], row["shape"], row["size"]


def _movement_alignment(displacement, expected, confidence):
    """Accept movement only with reliable localization and directional evidence."""
    magnitude = hypot(*displacement) if displacement is not None else 0.0
    expected_magnitude = hypot(*expected) if expected is not None else 0.0
    if magnitude < 2 or expected_magnitude <= 1e-9 or confidence < .65:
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


class BehaviourController:
    def __init__(self):
        self.detector = Detector()
        self.strategy = None
        self.player = None
        self.visible = []
        self.cursor = None
        self.pending = None
        self.effects = {}
        self.reliability = {}
        self.blocked = {}
        self.movement_transitions = deque(maxlen=128)
        self.oscillating_edges = {}
        self.target_failures = {}
        self.target_failure_positions = {}
        self.action_targets = {}
        self.pending_achievement_confirmations = {}
        self.measurement_confirmed_actions = set()
        self.evidence = deque(maxlen=12)
        self.track_id = None
        self.track_votes = {}
        self.motion_detector = Detector()
        self.motion_votes = {}
        self.motion_id = None
        self.localization_source = None
        self.last_step = None
        self.viewport = (1, 1)
        self.now = 0.0
        self.last_player_point = None
        self.tracking_confidence = 1.0
        self.inconsistent_actions = 0
        self.reacquisition_pending = False
        self.selected_target = None
        self.selected_target_point = None
        self.selected_target_size = 0.0
        self.target_misses = {}
        self.resolved_targets = set()
        self.resolved_target_points = {}
        self.target_progress = {}

    def install(self, strategy):
        old_player = self.strategy["player"] if self.strategy else None
        old_controls = self.strategy["controls"] if self.strategy else None
        if old_player != strategy["player"] or old_controls != strategy["controls"]:
            self.pending = None
        if old_player != strategy["player"]:
            self.track_id = None
            self.track_votes.clear()
            self.motion_detector = Detector()
            self.motion_votes.clear()
            self.motion_id = None
            self.last_player_point = None
            self.tracking_confidence = 1.0
            self.inconsistent_actions = 0
            self.reacquisition_pending = False
        if old_controls != strategy["controls"]:
            old_directions = ({row["key"]: row["direction"]
                for row in old_controls.get("movement", ())} if old_controls else {})
            new_directions = {row["key"]: row["direction"]
                for row in strategy["controls"].get("movement", ())}
            self.effects = {keys: effect for keys, effect in self.effects.items()
                if all(old_directions.get(key) == new_directions.get(key) for key in keys)}
            self.blocked.clear()
            self.oscillating_edges.clear()
        self.strategy = strategy
        priorities = {(row["behaviour"], _descriptor(row["target"])): row["priority"]
                      for row in strategy["guidance"]}
        self.visible = [(kind, identity, objects, priorities[(kind, identity)])
                        for kind, identity, objects, *_ in self.visible
                        if (kind, identity) in priorities]

    def reset_episode_context(self):
        """Clear observations and route state while retaining learned controls."""
        self.detector = Detector()
        self.motion_detector = Detector()
        self.player = None
        self.visible = []
        self.cursor = None
        self.pending = None
        self.blocked.clear()
        self.movement_transitions.clear()
        self.oscillating_edges.clear()
        self.target_failures.clear()
        self.target_failure_positions.clear()
        self.action_targets.clear()
        self.pending_achievement_confirmations.clear()
        self.measurement_confirmed_actions.clear()
        self.evidence.clear()
        self.track_id = None
        self.track_votes.clear()
        self.motion_votes.clear()
        self.motion_id = None
        self.localization_source = None
        self.last_step = None
        self.last_player_point = None
        self.tracking_confidence = 1.0
        self.inconsistent_actions = 0
        self.reacquisition_pending = False
        self.selected_target = None
        self.selected_target_point = None
        self.selected_target_size = 0.0
        self.target_misses.clear()
        self.resolved_targets.clear()
        self.resolved_target_points.clear()
        self.target_progress.clear()
        # Keep self.strategy, validated movement effects, and learned reliability.

    def movement_keys(self, step):
        bindings = self.strategy["controls"]["movement"] if self.strategy else ()
        return tuple(sorted(key for key in step.get("keys", ())
                            if any(key == row["key"] for row in bindings)))

    def _player(self, objects, keys):
        if not objects:
            return None
        vectors = self.strategy["controls"]["movement"]
        direction = np.sum([DIRECTION[row["direction"]] for row in vectors
                            if row["key"] in keys], axis=0) if keys else None
        if direction is not None and hypot(*direction):
            correlated = []
            for item in objects:
                if item.displacement is None or hypot(*item.displacement) < 2:
                    continue
                delta = np.asarray(item.displacement, dtype=float)
                alignment = float(np.dot(direction, delta) /
                    (hypot(*direction) * hypot(*delta)))
                if alignment >= .45:
                    correlated.append((alignment, item))
            if correlated:
                correlated.sort(key=lambda row: (row[0], row[1].confidence), reverse=True)
                best_alignment, best = correlated[0]
                runner = correlated[1] if len(correlated) > 1 else None
                if runner is None or best_alignment - runner[0] >= .12 or best.confidence > runner[1].confidence:
                    self.track_id = best.id
                    self.track_votes[best.id] = self.track_votes.get(best.id, 0.0) + 1.0
                    return best
        if len(objects) == 1:
            self.track_id = objects[0].id
            return objects[0]
        self.track_votes = {item.id: self.track_votes.get(item.id, 0) * .85
                            for item in objects}
        if direction is not None:
            for item in objects:
                if item.displacement is not None:
                    dx, dy = item.displacement
                    if abs(dx) + abs(dy) >= 2:
                        projection = float(np.dot(direction, (dx, dy))) / hypot(dx, dy)
                        self.track_votes[item.id] += max(-.6, min(1, projection))
        tracked = next((item for item in objects if item.id == self.track_id), None)
        if tracked is not None and tracked.confidence >= .9:
            return tracked
        ranked = sorted(objects, key=lambda obj: self.track_votes[obj.id], reverse=True)
        if self.track_votes[ranked[0].id] - self.track_votes[ranked[1].id] >= .85:
            self.track_id = ranked[0].id
            return ranked[0]
        return None

    def _motion_player(self, frame, keys):
        """Recover a visual identity from repeatedly input-correlated components."""
        height, width = frame.shape[:2]
        scale = max(1, max(width, height) / 640)
        small = cv2.resize(frame, (int(width / scale), int(height / scale)),
                           interpolation=cv2.INTER_AREA)
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
        candidates = [item for colour in COLOURS
                      for item in self.motion_detector.detect(small, (colour, None, None), hsv=hsv)]
        if keys:
            directions = self.strategy["controls"]["movement"]
            direction = tuple(sum(DIRECTION[row["direction"]][axis] for row in directions
                                  if row["key"] in keys) for axis in (0, 1))
            if hypot(*direction):
                votes = {}
                for item in candidates:
                    delta = item.displacement
                    score, history = self.motion_votes.get(item.id, (0.0, frozenset()))
                    score *= .87
                    if delta is not None and 1.7 <= hypot(*delta) <= 45:
                        alignment = sum(a * b for a, b in zip(delta, direction)) / (
                            hypot(*delta) * hypot(*direction))
                        if alignment >= .78:
                            score += 1.0
                            history = history | {direction}
                        elif alignment <= -.50:
                            score -= .85
                    votes[item.id] = score, history
                self.motion_votes = votes
                ranked = sorted(candidates, key=lambda item: votes[item.id][0], reverse=True)
                if ranked:
                    first = ranked[0]
                    score, history = votes[first.id]
                    # Multiple overlapping hue masks can represent the same sprite.
                    runner = next((item for item in ranked[1:] if dist(first.point, item.point) > 13), None)
                    if (score >= 1.8 and len(history) >= 2 and
                            (runner is None or score - votes[runner.id][0] >= .55)):
                        self.motion_id = first.id
        candidate = next((item for item in candidates if item.id == self.motion_id), None)
        if candidate is None:
            return None
        return Object(candidate.id, tuple(point * scale for point in candidate.point),
                      candidate.size * scale, .86, None)

    def observe(self, image, now, *, previous_step=None, previous_action_id=None, physical=None):
        self.now = now
        previous_target_ids = {(kind, descriptor, obj.id)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= .65}
        last_player = self.player.point if self.player is not None else self.last_player_point
        self.player, self.visible = None, []
        self.localization_source = None
        if physical == "completed" and previous_step and previous_step.get("mouse_position"):
            self.cursor = tuple(previous_step["mouse_position"])
        if not self.strategy or not image:
            return None
        frame = cv2.imdecode(np.frombuffer(image, np.uint8), cv2.IMREAD_COLOR)
        if frame is None:
            return None
        height, width = frame.shape[:2]
        self.viewport = width, height
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        player = self.strategy["player"]
        detections = {}

        def detect(descriptor):
            identity = _descriptor(descriptor)
            if identity not in detections:
                detections[identity] = self.detector.detect(frame, identity, hsv=hsv)
            return detections[identity]

        if player["mode"] == "visual":
            pending_matches = (self.pending is None or self.pending.action_id is None or
                previous_action_id == self.pending.action_id)
            action_confirmed = (physical == "completed" and bool(previous_action_id) and
                pending_matches)
            keys = self.movement_keys(previous_step or {}) if action_confirmed else ()
            candidate = self._player(detect(player["identity"]), keys)
            movement_validated = False
            if candidate is not None and physical == "completed" and keys:
                expected = self._expected_direction(keys)
                measured = candidate.displacement
                if measured is None and last_player is not None:
                    measured = tuple(now_value - old_value for now_value, old_value in
                                     zip(candidate.point, last_player))
                measured_distance = hypot(*measured) if measured is not None else 0.0
                if measured_distance < 2:
                    # A stable player with no displacement indicates a blocked
                    # move, not a bad identity match.
                    pass
                elif _movement_alignment(measured, expected,
                        candidate.confidence * self.tracking_confidence):
                    movement_validated = True
                    self.tracking_confidence = min(1.0, self.tracking_confidence + .1)
                    self.inconsistent_actions = 0
                else:
                    self.tracking_confidence *= .65
                    self.inconsistent_actions += 1
                    if self.inconsistent_actions >= 3:
                        self.track_id = None
                        self.track_votes.clear()
                        self.reacquisition_pending = True
                        candidate = None
            if candidate is not None:
                if self.reacquisition_pending:
                    self.tracking_confidence = max(.65, self.tracking_confidence)
                    self.inconsistent_actions = 0
                    self.reacquisition_pending = False
                self.player = Object(candidate.id, candidate.point, candidate.size,
                    candidate.confidence * self.tracking_confidence, candidate.displacement)
                self.localization_source = ("visual_descriptor+action_correlated"
                    if movement_validated else "visual_descriptor")
            else:
                # The unrestricted colour and motion pass is a fallback only when
                # descriptor-based localization cannot provide a reliable player.
                motion_player = self._motion_player(frame, keys)
                if motion_player is not None:
                    self.tracking_confidence = .8
                    self.inconsistent_actions = 0
                    self.reacquisition_pending = False
                    self.player = Object(motion_player.id, motion_player.point,
                        motion_player.size, motion_player.confidence * .8,
                        motion_player.displacement)
                    self.localization_source = "action_correlated"
        else:
            anchor = self.cursor if player["mode"] == "cursor" else player["anchor"]
            if anchor is not None:
                self.player = Object(0, (anchor[0] * width, anchor[1] * height), 0, .95, None)
                self.localization_source = player["mode"]
        if self.player is not None:
            self.last_player_point = self.player.point
        for row in self.strategy["guidance"]:
            targets = []
            for obj in detect(row["target"]):
                if self.player is not None:
                    separation = dist(self.player.point, obj.point)
                    player_detail = (obj.size <= self.player.size * .5 and
                        separation <= max(8.0, self.player.size * .60))
                    if player_detail:
                        continue
                targets.append(obj)
            if targets:
                self.visible.append((row["behaviour"], _descriptor(row["target"]), targets,
                                     row["priority"]))
        visible_target_ids = {(kind, descriptor, obj.id)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= .65}
        reliable_visible_target_ids = {(kind, descriptor, obj.id)
            for kind, descriptor, objects, _priority in self.visible for obj in objects
            if obj.confidence >= .8}
        tracked_target_ids = (previous_target_ids | set(self.target_misses) | set(self.resolved_targets) |
            set(self.target_failures) | set(self.target_progress))
        if self.selected_target is not None:
            tracked_target_ids.add(self.selected_target)
        for identity in tracked_target_ids:
            if identity in visible_target_ids:
                had_gap = self.target_misses.pop(identity, None) is not None
                if had_gap:
                    self.target_failures.pop(identity, None)
                    self.target_failure_positions.pop(identity, None)
                if identity in reliable_visible_target_ids:
                    pending = self.pending_achievement_confirmations.get(identity)
                    if pending is not None:
                        # A reliable reappearance disproves an unconfirmed
                        # disappearance or resource-only attribution.
                        pending.clear()
                        self.pending_achievement_confirmations.pop(identity, None)
                continue
            misses = self.target_misses.get(identity, 0) + 1
            if misses > 2:
                self.target_misses.pop(identity, None)
                self.resolved_targets.discard(identity)
                self.resolved_target_points.pop(identity, None)
                self.target_failures.pop(identity, None)
                self.target_failure_positions.pop(identity, None)
                self.target_progress.pop(identity, None)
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
        return self._feedback(physical, previous_action_id)

    def _feedback(self, physical, action_id=None):
        move = self.pending
        if not move:
            return None
        if move.action_id is not None and action_id != move.action_id:
            return None
        if physical in {"failed", "mismatch", "interrupted", "error", "timeout"}:
            self.pending = None
            return {"outcome": "execution_failed", "action_id": move.action_id,
                    "guided_behaviours": move.strategies, "outcomes": []}
        if physical == "completed" and move.confirmed_at is None:
            move.confirmed_at = self.now
        if move.confirmed_at is None:
            if physical == "unavailable" and self.now - move.started >= 1.5:
                self.pending = None
                return {"outcome": "execution_unavailable", "action_id": move.action_id,
                        "guided_behaviours": move.strategies, "outcomes": []}
            return None
        expired = self.now - move.confirmed_at >= .75
        if self.player is None:
            if expired:
                self.pending = None
                return {"action_id": move.action_id,
                    "input_execution_completed": True,
                    "movement_confirmed": False,
                    "movement_status": "unreliable_localization",
                    "outcomes": [], "guided_behaviours": move.strategies}
            return None
        point = self.player.point
        displacement = tuple(b - a for a, b in zip(move.origin, point))
        expected = self._expected_direction(move.keys)
        movement_confirmed = _movement_alignment(displacement, expected,
            self.player.confidence)
        if movement_confirmed:
            move.validated_displacement = displacement
        move.moved |= movement_confirmed
        movement_confirmed = move.moved
        move.stable = move.stable + 1 if dist(point, move.last_point) < 1.5 else 0
        move.last_point = point
        continuous = self.strategy["controls"]["motion"] == "continuous"
        needs_settle = bool(move.keys) and self.strategy["player"]["mode"] == "visual"
        if needs_settle and not continuous and not expired and not (move.moved and move.stable >= 2):
            return None
        self.pending = None
        movement_attempted = bool(move.keys) and hypot(*expected) > 0
        localization_reliable = self.player.confidence >= .65
        if (movement_attempted and hypot(*displacement) >= 2 and
                not _movement_alignment(displacement, expected, self.player.confidence)):
            localization_reliable = False
        blocked = needs_settle and movement_attempted and not move.moved and localization_reliable
        if blocked:
            self.blocked[self._edge_key(move.origin, move.keys)] = (
                self.now + BLOCKED_EDGE_TTL_S)
        if move.validated_displacement is not None and move.keys:
            old = self.effects.get(move.keys)
            validated = move.validated_displacement
            self.effects[move.keys] = (validated if old is None else
                tuple(.65 * a + .35 * b for a, b in zip(old, validated)))
            self._record_transition(move, point)
        outcomes = []
        for kind, descriptor, target, priority in move.targets:
            current = next((obj for group, identity, objects, _priority in self.visible
                            if group == kind and identity == descriptor
                            for obj in objects if obj.id == target.id), None)
            if not localization_reliable:
                outcome = "unreliable_localization"
            elif current:
                near = dist(point, current.point) <= max(12,
                    (self.player.size + current.size) * .7)
                if near and self.player.confidence >= .65 and kind in {"collect", "approach", "interact"}:
                    outcome = "reached"
                else:
                    target_vector = tuple(current.point[index] - move.origin[index]
                        for index in (0, 1))
                    move_vector = self._expected_direction(move.keys)
                    alignment = (sum(a * b for a, b in zip(target_vector, move_vector)) /
                        max(1e-6, hypot(*target_vector) * hypot(*move_vector)))
                    detour = (movement_confirmed and self._target_direct_blocked(
                        (kind, descriptor, current, priority), move.origin) and
                        abs(alignment) < .75)
                    progress_key = (kind, descriptor, target.id)
                    progress = self.target_progress.get(progress_key)
                    if progress is None:
                        progress = {"origin": move.origin,
                            "initial_distance": dist(move.origin, current.point),
                            "last_distance": dist(move.origin, current.point),
                            "last_action_id": None}
                    current_distance = dist(point, current.point)
                    if kind == "avoid":
                        net_change = current_distance - progress["initial_distance"]
                    else:
                        net_change = progress["initial_distance"] - current_distance
                    if not movement_confirmed:
                        outcome = "movement_unconfirmed"
                    elif detour and current_distance > progress["last_distance"] + 2:
                        outcome = "temporary_detour"
                    elif net_change > 2:
                        outcome = "distance_improved"
                    elif net_change < -2:
                        outcome = "movement_away"
                    elif abs(current_distance - progress["last_distance"]) <= 2:
                        outcome = "no_progress"
                    else:
                        outcome = "no_progress"
                    progress["last_distance"] = current_distance
                    progress["last_action_id"] = move.action_id
                    self.target_progress[progress_key] = progress
            elif (self.player.confidence >= .65 and
                    dist(point, target.point) <= max(12, self.player.size + target.size)):
                outcome = ("target_disappeared_near" if kind == "collect" else
                    "target_disappeared" if kind in {"approach", "avoid"} else
                    "interaction_effect_unconfirmed")
            elif kind == "interact" and "interact" in move.strategies:
                outcome = "interaction_effect_observed"
            elif kind == "attack" and "attack" in move.strategies:
                outcome = "attack_effect_observed"
            else:
                outcome = "target_lost"
            key = kind, descriptor
            target_identity = kind, descriptor, target.id
            if outcome in {"distance_improved", "temporary_detour", "collected",
                           "interaction_completed", "interaction_effect_observed",
                           "attack_effect_observed"}:
                self.target_failures.pop(target_identity, None)
                self.target_failure_positions.pop(target_identity, None)
            elif outcome in {"movement_away", "no_progress"}:
                self.target_failures[target_identity] = self.target_failures.get(
                    target_identity, 0) + 1
                self.target_failure_positions[target_identity] = (
                    current.point if current else target.point)
            if outcome in {"distance_improved", "movement_away", "no_progress",
                           "temporary_detour"}:
                signal = {"distance_improved": 1, "movement_away": 0,
                    "no_progress": .25, "temporary_detour": .65}[outcome]
                self.reliability[key] = .85 * self.reliability.get(key, .65) + .15 * signal
            outcomes.append({"behaviour": kind, "target_id": target.id,
                             "descriptor": descriptor, "priority": priority,
                             "outcome": outcome})
            if outcome == "target_disappeared_near" and move.action_id:
                pending = self.pending_achievement_confirmations.setdefault(
                    target_identity, {})
                evidence = pending.get(str(move.action_id), {})
                if evidence.get("resource_increase"):
                    outcomes[-1]["outcome"] = "collection_confirmed"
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
                    pending[str(move.action_id)] = {**evidence,
                        "target_disappeared_near": True, "observed_at": self.now,
                        "target_point": target.point}
            if outcome in {"collected", "interaction_completed"}:
                resolved_identity = (kind, descriptor, target.id)
                self.resolved_targets.add(resolved_identity)
                self.resolved_target_points[resolved_identity] = target.point
                if self.selected_target == (kind, descriptor, target.id):
                    self.selected_target = None
                    self.selected_target_point = None
        if not outcomes and not blocked and not movement_attempted:
            return None
        result = {"blocked": blocked, "displacement": displacement,
                  "input_execution_completed": move.confirmed_at is not None,
                  "movement_confirmed": bool(move.moved), "outcomes": outcomes,
                  "movement_status": ("unreliable_localization" if not localization_reliable else
                    "moved" if move.moved else "blocked" if blocked else "no_movement"),
                  "guided_behaviours": move.strategies}
        if move.strategies or blocked:
            self.evidence.append(result)
        return result

    @property
    def settling(self):
        return bool(self.pending and self.pending.keys and
                    self.pending.confirmed_at is not None and
                    self.strategy["controls"]["motion"] == "discrete")

    def targets(self):
        if self.player is None or self.player.confidence < .65:
            return ()
        visible_ids = {(kind, identity, obj.id) for kind, identity, objects, _priority
                       in self.visible for obj in objects if obj.confidence >= .65}
        if not self.visible:
            return ()
        candidates = []
        selected = None
        for visible_index, (kind, identity, detected, priority) in enumerate(self.visible):
            detected = [obj for obj in detected if obj.confidence >= .65]
            if not detected:
                continue
            detected_ids = {obj.id for obj in detected}
            for prior_identity, failure_count in tuple(self.target_failures.items()):
                if (prior_identity[:2] != (kind, identity) or
                        prior_identity[2] in detected_ids):
                    continue
                prior_point = self.target_failure_positions.get(prior_identity)
                nearby = [obj for obj in detected if prior_point is not None and
                    dist(prior_point, obj.point) <= max(20.0, obj.size * 2.5)]
                if nearby:
                    replacement = min(nearby,
                        key=lambda obj: dist(prior_point, obj.point))
                    current_identity = (kind, identity, replacement.id)
                    self.target_failures[current_identity] = max(failure_count,
                        self.target_failures.get(current_identity, 0))
                    self.target_failure_positions[current_identity] = replacement.point
                    self.target_failures.pop(prior_identity, None)
                    self.target_failure_positions.pop(prior_identity, None)
                    if self.selected_target == prior_identity:
                        self.selected_target = current_identity
            actionable = []
            for obj in detected:
                target_identity = kind, identity, obj.id
                if self.target_failures.get(target_identity, 0) >= 3:
                    prior_point = self.target_failure_positions.get(target_identity)
                    if prior_point is None or dist(prior_point, obj.point) <= max(20, obj.size * 2.5):
                        if self.selected_target == target_identity:
                            self.selected_target = None
                            self.selected_target_point = None
                        continue
                    self.target_failures.pop(target_identity, None)
                    self.target_failure_positions.pop(target_identity, None)
                actionable.append(obj)
            detected = actionable
            if not detected:
                continue
            for resolved_identity in tuple(self.resolved_targets):
                if resolved_identity[:2] != (kind, identity):
                    continue
                point = self.resolved_target_points.get(resolved_identity)
                nearby = [obj for obj in detected if point is not None and
                    dist(point, obj.point) <= max(20.0, obj.size * 2.5)]
                if nearby:
                    current = min(nearby, key=lambda obj: dist(point, obj.point))
                    replacement = Object(resolved_identity[2], current.point,
                        current.size, current.confidence, current.displacement)
                    detected = [replacement if obj is current else obj for obj in detected]
                    self.resolved_target_points[resolved_identity] = current.point
            objects = [obj for obj in detected
                       if (kind, identity, obj.id) not in self.resolved_targets]
            if not objects:
                continue
            existing = next((obj for obj in objects if self.selected_target ==
                (kind, identity, obj.id)), None)
            if existing is None and self.selected_target is not None and self.selected_target[:2] == (kind, identity):
                radius = max(20.0, self.selected_target_size * 2.5)
                nearby = [obj for obj in objects if self.selected_target_point is not None and
                    dist(self.selected_target_point, obj.point) <= radius]
                if nearby:
                    existing = min(nearby, key=lambda obj:
                        dist(self.selected_target_point, obj.point))
                    old_id = self.selected_target[2]
                    existing = Object(old_id, existing.point, existing.size,
                        existing.confidence, existing.displacement)
                    objects = [existing if obj in nearby else obj for obj in objects]
                    self.visible[visible_index] = (kind, identity, objects, priority)
                    self.selected_target = (kind, identity, old_id)
            target = existing or min(objects, key=lambda obj:
                dist(self.player.point, obj.point) if self.player is not None else 0)
            row = (kind, identity, target, priority)
            candidates.append(row)
            if existing is not None:
                selected = row
        if not candidates:
            return ()
        best = max(candidates, key=lambda row: (row[3],
            -dist(self.player.point, row[2].point) if self.player is not None else 0))
        if selected is None:
            if self.selected_target is not None:
                old_kind, old_identity, _old_id = self.selected_target
                old_priority = next((row["priority"] for row in self.strategy["guidance"]
                    if row["behaviour"] == old_kind and
                    _descriptor(row["target"]) == old_identity), -1.0)
                if best[3] <= old_priority:
                    return ()
            selected = best
            self.selected_target = (selected[0], selected[1], selected[2].id)
            self.selected_target_point = selected[2].point
            self.selected_target_size = selected[2].size
        elif best[3] > selected[3]:
            selected = best
            self.selected_target = (selected[0], selected[1], selected[2].id)
            self.selected_target_point = selected[2].point
            self.selected_target_size = selected[2].size
        else:
            self.selected_target_point = selected[2].point
            self.selected_target_size = selected[2].size
        return (selected,)

    def _expected_direction(self, keys):
        direction = [0.0, 0.0]
        for row in self.strategy["controls"]["movement"] if self.strategy else ():
            if row["key"] in keys:
                vector = DIRECTION[row["direction"]]
                direction[0] += vector[0]
                direction[1] += vector[1]
        return tuple(direction)

    def _position_cell(self, point):
        cell_size = max(12.0, min(self.viewport) * .08)
        return tuple(round(value / cell_size) for value in point)

    def _edge_key(self, point, keys):
        return self._position_cell(point), tuple(sorted(keys))

    def _edge_blocked(self, point, keys):
        edge = self._edge_key(point, keys)
        blocked_until = self.blocked.get(edge, 0.0)
        oscillating_until = self.oscillating_edges.get(edge, 0.0)
        return max(blocked_until, oscillating_until) > self.now

    def _target_direct_blocked(self, target, origin):
        vector = tuple(target[2].point[index] - origin[index] for index in (0, 1))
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
        source = self._position_cell(move.origin)
        destination_cell = self._position_cell(destination)
        if source == destination_cell:
            return
        self.movement_transitions.append({"from": source, "to": destination_cell,
            "from_position": tuple(move.origin), "to_position": tuple(destination),
            "keys": move.keys, "action_id": move.action_id, "at": self.now})
        rows = list(self.movement_transitions)[-4:]
        if (len(rows) == 4 and rows[0]["from"] == rows[2]["from"] and
                rows[0]["to"] == rows[2]["to"] and rows[1]["from"] == rows[3]["from"] and
                rows[1]["to"] == rows[3]["to"] and rows[0]["from"] == rows[1]["to"] and
                rows[0]["to"] == rows[1]["from"]):
            for row in rows:
                edge = (row["from"], row["keys"])
                self.oscillating_edges[edge] = self.now + 4.0

    def apply_measurement_feedback(self, measurements):
        """Attach positive, execution-attributed objective evidence to action targets."""
        if not isinstance(measurements, dict):
            return []
        try:
            reward = float(measurements.get("reward") or 0)
        except (TypeError, ValueError):
            return []
        request_id = str(measurements.get("request_id") or "unknown")
        indicator_changes = dict(measurements.get("indicator_changes") or {})
        resource_changes = dict(measurements.get("resource_indicator_changes") or {})
        resource_increased = any(isinstance(value, (int, float)) and
            not isinstance(value, bool) and value > 0 for value in resource_changes.values())
        if not isfinite(reward) or (reward <= 0 and not resource_increased):
            return []
        confirmed = []
        for action_id in measurements.get("attributed_action_ids", ()) or ():
            action_id = str(action_id)
            dedupe_key = (request_id, action_id)
            if dedupe_key in self.measurement_confirmed_actions:
                continue
            identities = self.action_targets.get(action_id, ())
            if not identities:
                continue
            self.measurement_confirmed_actions.add(dedupe_key)
            for kind, descriptor, target_id in identities:
                identity = kind, descriptor, target_id
                self.target_failures.pop(identity, None)
                self.target_failure_positions.pop(identity, None)
                evidence = self.pending_achievement_confirmations.get(identity, {}).get(
                    action_id, {})
                if kind == "collect" and resource_increased:
                    if evidence.get("target_disappeared_near"):
                        outcome = "collection_confirmed"
                        pending = self.pending_achievement_confirmations[identity]
                        pending.pop(action_id, None)
                        if not pending:
                            self.pending_achievement_confirmations.pop(identity, None)
                    else:
                        outcome = "resource_change_unconfirmed"
                        pending = self.pending_achievement_confirmations.setdefault(identity, {})
                        pending[action_id] = {**evidence, "resource_increase": True,
                            "measurement_request_id": request_id,
                            "resource_indicator_changes": resource_changes}
                elif kind == "collect":
                    outcome = "objective_measurement_unconfirmed"
                else:
                    outcome = "objective_progress_confirmed"
                row = {"behaviour": kind, "target_id": target_id,
                    "descriptor": descriptor, "outcome": outcome,
                    "action_id": action_id,
                    "measurement_request_id": request_id,
                    "indicator_changes": indicator_changes,
                    "resource_indicator_changes": resource_changes}
                if outcome == "collection_confirmed":
                    self.resolved_targets.add(identity)
                    target_point = next((obj.point for group, descriptor_row, objects, _priority
                        in self.visible if group == kind and descriptor_row == descriptor
                        for obj in objects if obj.id == target_id), None)
                    target_point = target_point or evidence.get("target_point")
                    if target_point is not None:
                        self.resolved_target_points[identity] = target_point
                    if self.selected_target == identity:
                        self.selected_target = None
                        self.selected_target_point = None
                self.evidence.append({"outcome": outcome,
                    "action_id": action_id, "outcomes": [row]})
                confirmed.append(row)
        return confirmed

    def evaluate(self, step, targets):
        """Return an executable step and its potential benefit from current pixels."""
        keys = self.movement_keys(step)
        if self.player is None:
            if self.strategy and self.strategy["shoot"] and self.strategy["controls"]["shoot"]["key"]:
                changed = dict(step)
                shoot = self.strategy["controls"]["shoot"]["key"]
                changed["keys"] = list(dict.fromkeys([*step.get("keys", ()), shoot]))
                return changed, .5, .8, ("shoot",)
            return step, 0.0, 0.0, ()
        if self.player.confidence < .65:
            return step, 0.0, 0.0, ()
        origin = self.player.point
        controls = self.strategy["controls"]
        width, height = self.viewport
        end = origin
        if keys and not self._edge_blocked(origin, keys):
            dx, dy = self.effects.get(keys, (0.0, 0.0))
            if keys not in self.effects:
                scale = max(6, min(width, height) * .033)
                for row in controls["movement"]:
                    if row["key"] in keys:
                        x, y = DIRECTION[row["direction"]]
                        dx, dy = dx + x * scale, dy + y * scale
            end = (max(0, min(width - 1, origin[0] + dx)),
                   max(0, min(height - 1, origin[1] + dy)))
        elif self.strategy["player"]["mode"] == "cursor" and step.get("mouse_position"):
            end = tuple(value * size for value, size in zip(step["mouse_position"], self.viewport))
        changed = dict(step)
        changed["keys"] = list(step.get("keys", ()))
        changed["mouse_buttons"] = list(step.get("mouse_buttons", ()))

        def apply(binding, aim=None):
            if binding["key"] and binding["key"] not in changed["keys"]:
                changed["keys"].append(binding["key"])
            if binding["mouse_button"] and (aim is not None or self.cursor is not None):
                if binding["mouse_button"] not in changed["mouse_buttons"]:
                    changed["mouse_buttons"].append(binding["mouse_button"])
                if aim is None:
                    changed["mouse_position"] = self.cursor
            if aim is not None:
                changed["mouse_position"] = [aim[0] / width, aim[1] / height]
            return bool(binding["key"] or (binding["mouse_button"] and
                                          (aim is not None or self.cursor is not None)))

        scores, weights, active = [], [], []
        for row in targets:
            kind, identity, target = row[:3]
            if target.confidence < .65:
                continue
            priority = row[3] if len(row) > 3 else 1.0
            before = dist(origin, target.point)
            after = dist(end, target.point)
            gain = (before - after) / max(8, dist(origin, end))
            direct_blocked = self._target_direct_blocked(
                (kind, identity, target, priority), origin)
            movement_vector = self._expected_direction(keys)
            target_vector = tuple(target.point[index] - origin[index] for index in (0, 1))
            alignment = (sum(a * b for a, b in zip(movement_vector, target_vector)) /
                max(1e-6, hypot(*movement_vector) * hypot(*target_vector)))
            if direct_blocked and keys and abs(alignment) < .75:
                # A sideways step is useful when the shortest route is blocked,
                # even if it temporarily increases distance to the target.
                gain = max(gain, .25)
            if kind == "avoid":
                danger = 1 / (1 + before / (min(width, height) * .16))
                gain *= -1.7 * danger
            if (priority > 0 and kind == "interact" and
                    before <= max(14, (target.size + self.player.size) * .7)):
                binding = controls["interact"]
                gain += float(apply(binding, target.point if binding["mouse_button"] else None))
            if priority > 0 and kind == "attack" and controls["aim"] == "cursor":
                gain = float(apply(controls["attack"], target.point))
            elif priority > 0 and kind == "attack" and (
                    controls["aim"] == "none" or gain > .25):
                gain += .7 * float(apply(controls["attack"]))
            confidence = min(self.player.confidence, target.confidence)
            effectiveness = self.reliability.get((kind, identity), .7)
            scores.append(priority * gain * confidence * effectiveness)
            weights.append(priority * confidence * effectiveness)
            if priority > 0 and gain > .045:
                active.append(kind)
        if self.strategy["shoot"] and apply(controls["shoot"]):
            scores.append(.25)
            weights.append(.85)
            active.append("shoot")
        edge_blocked = bool(keys) and self._edge_blocked(origin, keys)
        return changed, sum(scores) - (1.25 if edge_blocked else 0), \
            max(weights, default=0), tuple(dict.fromkeys(active))

    def dispatched(self, step, strategies, action_id=None, targets=None):
        if not self.player:
            return False
        if self.pending is not None:
            return False
        self.pending = Movement(self.movement_keys(step), self.player.point, self.now,
            self.targets() if targets is None else tuple(targets),
            self.player.confidence, self.player.point, strategies=strategies,
            action_id=action_id)
        if action_id:
            self.action_targets[str(action_id)] = tuple(
                (row[0], row[1], row[2].id) for row in self.pending.targets)
            while len(self.action_targets) > 128:
                expired = next(iter(self.action_targets))
                self.action_targets.pop(expired)
                for identity, pending in tuple(self.pending_achievement_confirmations.items()):
                    pending.pop(expired, None)
                    if not pending:
                        self.pending_achievement_confirmations.pop(identity, None)
                self.measurement_confirmed_actions = {key for key in
                    self.measurement_confirmed_actions if key[1] != expired}
        return True
