"""Visual feedback and action scoring for persistent V8 instructions."""
from collections import deque
from dataclasses import dataclass
from math import dist, hypot

import cv2
import numpy as np

from .perception import COLOURS, Detector, Object

DIRECTION = {"left": (-1, 0), "right": (1, 0), "up": (0, -1), "down": (0, 1)}
CARDINAL = dict(zip(("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"), DIRECTION))
CARDINAL.update(zip(("a", "d", "w", "s"), DIRECTION))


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
        self.resolved_targets = set()
        self.resolved_target_points = {}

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
        self.strategy = strategy
        priorities = {(row["behaviour"], _descriptor(row["target"])): row["priority"]
                      for row in strategy["guidance"]}
        self.visible = [(kind, identity, objects, priorities[(kind, identity)])
                        for kind, identity, objects, *_ in self.visible
                        if (kind, identity) in priorities]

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
            keys = self.movement_keys(previous_step or {}) if physical == "completed" else ()
            candidate = self._player(detect(player["identity"]), keys)
            movement_validated = False
            if candidate is not None and physical == "completed" and keys:
                expected = self._expected_direction(keys)
                measured = candidate.displacement
                if measured is None and last_player is not None:
                    measured = tuple(now_value - old_value for now_value, old_value in
                                     zip(candidate.point, last_player))
                if _movement_alignment(measured, expected,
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
            targets = [obj for obj in detect(row["target"])
                       if self.player is None or dist(self.player.point, obj.point) >
                       min(6, (obj.size + self.player.size) / 4)]
            if targets:
                self.visible.append((row["behaviour"], _descriptor(row["target"]), targets,
                                     row["priority"]))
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
        blocked = needs_settle and not move.moved and self.player.confidence >= .65
        if blocked:
            self.blocked[move.keys] = self.now + .45
        if move.validated_displacement is not None and move.keys:
            old = self.effects.get(move.keys)
            validated = move.validated_displacement
            self.effects[move.keys] = (validated if old is None else
                tuple(.65 * a + .35 * b for a, b in zip(old, validated)))
        outcomes = []
        for kind, descriptor, target, priority in move.targets:
            current = next((obj for group, identity, objects, _priority in self.visible
                            if group == kind and identity == descriptor
                            for obj in objects if obj.id == target.id), None)
            before = dist(move.origin, target.point)
            if current:
                near = dist(point, current.point) <= max(12, self.player.size + current.size)
                if near and self.player.confidence >= .65 and kind in {"collect", "approach", "interact"}:
                    outcome = "reached"
                else:
                    gain = ((before - dist(point, current.point)) *
                        (-1 if kind == "avoid" else 1)) if movement_confirmed else 0.0
                    outcome = ("distance_improved" if gain > 2 else
                        "distance_worsened" if gain < -2 else
                        "unchanged" if movement_confirmed else "movement_unconfirmed")
            elif (self.player.confidence >= .65 and
                    dist(point, target.point) <= max(12, self.player.size + target.size)):
                outcome = ("collected" if kind == "collect" else
                    "interaction_completed" if kind == "interact" else "target_disappeared_near")
            else:
                outcome = "target_lost"
            key = kind, descriptor
            if outcome in {"distance_improved", "distance_worsened", "unchanged"}:
                signal = {"distance_improved": 1, "distance_worsened": 0, "unchanged": .25}[outcome]
                self.reliability[key] = .85 * self.reliability.get(key, .65) + .15 * signal
            outcomes.append({"behaviour": kind, "target_id": target.id,
                             "descriptor": descriptor, "priority": priority,
                             "outcome": outcome})
            if outcome in {"collected", "interaction_completed"}:
                resolved_identity = (kind, descriptor, target.id)
                self.resolved_targets.add(resolved_identity)
                self.resolved_target_points[resolved_identity] = target.point
                if self.selected_target == (kind, descriptor, target.id):
                    self.selected_target = None
                    self.selected_target_point = None
        if not outcomes and not blocked:
            return None
        result = {"blocked": blocked, "displacement": displacement,
                  "input_execution_completed": move.confirmed_at is not None,
                  "movement_confirmed": bool(move.moved), "outcomes": outcomes,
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
        visible_ids = {(kind, identity, obj.id) for kind, identity, objects, _priority
                       in self.visible for obj in objects}
        # A fresh visual detection is evidence that a previously resolved target
        # remains actionable. Keep resolved identities across brief detector gaps.
        for identity in visible_ids:
            self.resolved_targets.discard(identity)
            self.resolved_target_points.pop(identity, None)
        if not self.visible:
            return ()
        candidates = []
        selected = None
        for visible_index, (kind, identity, detected, priority) in enumerate(self.visible):
            detected = list(detected)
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
                    self.resolved_targets.discard(resolved_identity)
                    self.resolved_target_points.pop(resolved_identity, None)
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
        origin = self.player.point
        controls = self.strategy["controls"]
        width, height = self.viewport
        end = origin
        if keys and self.blocked.get(keys, 0) <= self.now:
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
            priority = row[3] if len(row) > 3 else 1.0
            before = dist(origin, target.point)
            after = dist(end, target.point)
            gain = (before - after) / max(8, dist(origin, end))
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
        if self.blocked.get(keys, 0) > self.now:
            scores.append(-.9)
        return changed, sum(scores), max(weights, default=0), tuple(dict.fromkeys(active))

    def dispatched(self, step, strategies, action_id=None, targets=None):
        if not self.player:
            return False
        if self.pending is not None:
            return False
        self.pending = Movement(self.movement_keys(step), self.player.point, self.now,
            self.targets() if targets is None else tuple(targets),
            self.player.confidence, self.player.point, strategies=strategies,
            action_id=action_id)
        return True
