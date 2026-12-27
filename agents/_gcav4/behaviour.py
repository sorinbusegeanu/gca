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
        if old_controls != strategy["controls"]:
            self.effects.clear()
            self.blocked.clear()
        self.strategy = strategy

    def movement_keys(self, step):
        bindings = self.strategy["controls"]["movement"] if self.strategy else ()
        return tuple(sorted(key for key in step.get("keys", ())
                            if any(key == row["key"] for row in bindings)))

    def _player(self, objects, keys):
        if not objects:
            return None
        if len(objects) == 1:
            self.track_id = objects[0].id
            return objects[0]
        vectors = self.strategy["controls"]["movement"]
        direction = np.sum([DIRECTION[row["direction"]] for row in vectors
                            if row["key"] in keys], axis=0) if keys else None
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
        candidates = [item for colour in COLOURS if colour != "black"
                      for item in self.motion_detector.detect(small, (colour, None, "small"), hsv=hsv)]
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
            self.player = self._player(detect(player["identity"]), keys)
            motion_player = self._motion_player(frame, keys)
            if motion_player is not None:
                self.player = motion_player
                self.localization_source = "action_correlated"
            elif self.player is not None:
                self.localization_source = "visual_descriptor"
        else:
            anchor = self.cursor if player["mode"] == "cursor" else player["anchor"]
            if anchor is not None:
                self.player = Object(0, (anchor[0] * width, anchor[1] * height), 0, .95, None)
                self.localization_source = player["mode"]
        for row in self.strategy["guidance"]:
            targets = [obj for obj in detect(row["target"])
                       if self.player is None or dist(self.player.point, obj.point) >
                       min(6, (obj.size + self.player.size) / 4)]
            if targets:
                self.visible.append((row["behaviour"], _descriptor(row["target"]), targets))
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
        move.moved |= hypot(*displacement) >= 2
        move.stable = move.stable + 1 if dist(point, move.last_point) < 1.5 else 0
        move.last_point = point
        continuous = self.strategy["controls"]["motion"] == "continuous"
        needs_settle = bool(move.keys) and self.strategy["player"]["mode"] == "visual"
        if needs_settle and not continuous and not expired and not (move.moved and move.stable >= 2):
            return None
        self.pending = None
        blocked = needs_settle and not move.moved and move.confidence >= .8
        if blocked:
            self.blocked[move.keys] = self.now + .45
        if move.moved and move.keys:
            old = self.effects.get(move.keys, displacement)
            self.effects[move.keys] = tuple(.65 * a + .35 * b for a, b in zip(old, displacement))
        outcomes = []
        for kind, descriptor, target in move.targets:
            current = next((obj for group, identity, objects in self.visible
                            if group == kind and identity == descriptor
                            for obj in objects if obj.id == target.id), None)
            before = dist(move.origin, target.point)
            if current:
                gain = (before - dist(point, current.point)) * (-1 if kind == "avoid" else 1)
                outcome = "distance_improved" if gain > 2 else "distance_worsened" if gain < -2 else "unchanged"
            elif dist(point, target.point) <= max(12, self.player.size + target.size):
                outcome = "disappeared_near_player"
            else:
                outcome = "target_lost"
            key = kind, descriptor
            if outcome in {"distance_improved", "distance_worsened", "unchanged"}:
                signal = {"distance_improved": 1, "distance_worsened": 0, "unchanged": .25}[outcome]
                self.reliability[key] = .85 * self.reliability.get(key, .65) + .15 * signal
            outcomes.append({"behaviour": kind, "target_id": target.id,
                             "descriptor": descriptor, "outcome": outcome})
        if not outcomes and not blocked:
            return None
        result = {"blocked": blocked, "displacement": displacement, "outcomes": outcomes,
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
        if self.player is None:
            return ()
        nearest = [(kind, identity, min(objects, key=lambda obj: dist(self.player.point, obj.point)))
                   for kind, identity, objects in self.visible]
        threats = [row for row in nearest if row[0] == "avoid"]
        if len(threats) > 1:
            closest = min(threats, key=lambda row: dist(self.player.point, row[2].point))
            nearest = [row for row in nearest if row[0] != "avoid" or row == closest]
        return tuple(nearest)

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
        for kind, identity, target in targets:
            before = dist(origin, target.point)
            after = dist(end, target.point)
            gain = (before - after) / max(8, dist(origin, end))
            if kind == "avoid":
                danger = 1 / (1 + before / (min(width, height) * .16))
                gain *= -1.7 * danger
            if kind == "interact" and before <= max(14, (target.size + self.player.size) * .7):
                binding = controls["interact"]
                gain += float(apply(binding, target.point if binding["mouse_button"] else None))
            if kind == "attack" and controls["aim"] == "cursor":
                gain = float(apply(controls["attack"], target.point))
            elif kind == "attack" and (controls["aim"] == "none" or gain > .25):
                gain += .7 * float(apply(controls["attack"]))
            confidence = min(self.player.confidence, target.confidence)
            effectiveness = self.reliability.get((kind, identity), .7)
            scores.append(gain * confidence * effectiveness)
            weights.append(confidence * effectiveness)
            if gain > .045:
                active.append(kind)
        if self.strategy["shoot"] and apply(controls["shoot"]):
            scores.append(.25)
            weights.append(.85)
            active.append("shoot")
        if self.blocked.get(keys, 0) > self.now:
            scores.append(-.9)
        return changed, sum(scores), max(weights, default=0), tuple(dict.fromkeys(active))

    def dispatched(self, step, strategies, action_id=None):
        if not self.player:
            return False
        if self.pending is not None:
            return False
        self.pending = Movement(self.movement_keys(step), self.player.point, self.now,
            self.targets(), self.player.confidence, self.player.point, strategies=strategies,
            action_id=action_id)
        return True
