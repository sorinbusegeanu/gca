"""Bounded, episode-local visual and action-effect memory for hybrid agents."""

from __future__ import annotations

import json
import hashlib
import math
from collections import deque
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from PIL import Image

from agents.types import ContextEntry
from harnesses.base import ActionOutcome, HarnessObservation


@dataclass(frozen=True, slots=True)
class VisualMemoryItem:
    t: float
    observation_id: str
    captured_at_monotonic_s: float | None
    screenshot: Path
    scene_id: str | None
    fingerprint: str
    actions: tuple[dict[str, Any], ...] = ()
    strategically_relevant: bool = False


@dataclass(frozen=True, slots=True)
class ActionEffect:
    observation_id: str
    t: float
    actions: tuple[dict[str, Any], ...]
    completed: bool
    errors: tuple[str, ...]
    visual_change: bool
    scene_changed: bool
    assessment: str
    program_status: str | None = None
    program_reason: str | None = None
    input_events: tuple[dict[str, Any], ...] = ()
    episode_id: str | None = None
    scene_id: str | None = None
    context_key: str = "unknown"
    controller_id: str | None = None
    candidate_id: str | None = None
    execution_id: str | None = None
    actual_input: bool = False
    changed_pixel_fraction: float | None = None
    frame_difference: float | None = None
    estimated_movement: tuple[float, float] | None = None
    objective_progress: str | None = None
    trial_id: str | None = None
    objective_id: str | None = None
    target_id: str | None = None
    causal_status: str = "unknown"
    attribution_confidence: float = 0.0
    entity_changes: tuple[dict[str, Any], ...] = ()
    source_capture_timestamp: float | None = None
    post_observation_id: str | None = None
    post_capture_timestamp: float | None = None
    physical_dispatch_ids: tuple[str, ...] = ()
    pre_entities: tuple[dict[str, Any], ...] = ()
    post_entities: tuple[dict[str, Any], ...] = ()


class ActionEffectRelationshipMemory:
    """Episode-local repeated evidence linking dispatched actions to entity changes."""

    def __init__(self, *, capacity: int = 256):
        self.capacity = max(16, int(capacity))
        self.relationships: dict[str, dict[str, Any]] = {}
        self.environmental_motion: dict[str, list[float]] = {}

    def reset(self) -> None:
        self.relationships.clear()
        self.environmental_motion.clear()

    @staticmethod
    def _role(row: dict[str, Any]) -> str:
        return str(row.get("semantic_role") or row.get("entity_type") or "entity")

    def observe(self, *, previous: dict[str, dict[str, Any]], current: dict[str, dict[str, Any]],
                dispatches: list[dict[str, Any]], scene_id: str,
                timestamp_uncertain: bool = False) -> tuple[list[dict[str, Any]], str, float]:
        changes: list[dict[str, Any]] = []
        for track_id in set(previous) | set(current):
            before, after = previous.get(track_id), current.get(track_id)
            if before is None:
                changes.append({"track_id": track_id, "role": self._role(after or {}),
                                "effect": "appeared", "delta": None})
            elif after is None:
                changes.append({"track_id": track_id, "role": self._role(before),
                                "effect": "disappeared", "delta": None})
            else:
                old, new = before.get("centroid"), after.get("centroid")
                if (isinstance(old, (list, tuple)) and isinstance(new, (list, tuple)) and
                        len(old) >= 2 and len(new) >= 2):
                    dx, dy = float(new[0]) - float(old[0]), float(new[1]) - float(old[1])
                    if math.hypot(dx, dy) >= 2.0:
                        changes.append({"track_id": track_id, "role": self._role(after),
                                        "effect": "displaced", "delta": [dx, dy]})
        # No dispatched action is an environmental observation, never a positive
        # action reward. It establishes a per-role autonomous-motion baseline.
        if not dispatches:
            for change in changes:
                delta = change.get("delta")
                if change["effect"] == "displaced" and delta:
                    values = self.environmental_motion.setdefault(change["role"], [0.0, 0.0, 0.0])
                    values[0] += float(delta[0]); values[1] += float(delta[1]); values[2] += 1.0
            return changes, "environmental" if changes else "unknown", 0.0
        trials = {str(item.get("trial_id") or item.get("candidate_trial_id") or
                      item.get("execution_id") or "") for item in dispatches}
        trials.discard("")
        if timestamp_uncertain or len(trials) != 1:
            return changes, "uncertain", 0.0
        if not changes:
            candidates = {str(item.get("candidate_id") or "") for item in dispatches}
            for record in self.relationships.values():
                if record["scene_id"] == scene_id and record["candidate_id"] in candidates:
                    record["contradictions"] += 1
                    record["confidence"] = max(.05, float(record["confidence"]) - .16)
            return [], "neutral", .55
        supported_changes = []
        action_text = " ".join(str(item.get(name, "")) for item in dispatches
                                for name in ("action", "key", "candidate_id")).casefold()
        for change in changes:
            if change["role"] == "player":
                supported_changes.append(change)
                continue
            delta = change.get("delta") or (0.0, 0.0)
            magnitude = math.hypot(float(delta[0]), float(delta[1]))
            baseline = self.environmental_motion.get(change["role"])
            baseline_magnitude = (math.hypot(baseline[0] / baseline[2], baseline[1] / baseline[2])
                                  if baseline and baseline[2] else 0.0)
            interaction = any(word in action_text for word in
                              ("attack", "shoot", "click", "interact", "fire"))
            if interaction and magnitude > baseline_magnitude + 1.0:
                supported_changes.append(change)
        if not supported_changes:
            return changes, "uncertain", .25
        changes = supported_changes
        confidence = .55 if len(dispatches) == 1 else .65
        for dispatch in dispatches:
            candidate = str(dispatch.get("candidate_id") or "")
            if not candidate:
                continue
            for change in changes:
                key = f"{scene_id}|{candidate}|{change['role']}|{change['effect']}"
                record = self.relationships.setdefault(key, {"candidate_id": candidate,
                    "scene_id": scene_id, "role": change["role"], "effect": change["effect"],
                    "support": 0, "contradictions": 0, "confidence": 0.0,
                    "last_observation_id": None})
                record["support"] += 1
                record["confidence"] = min(.98, .45 + .12 * record["support"] -
                                           .18 * record["contradictions"])
        if len(self.relationships) > self.capacity:
            weakest = min(self.relationships, key=lambda key: (
                self.relationships[key]["confidence"], self.relationships[key]["support"]))
            self.relationships.pop(weakest, None)
        return changes, "action_attributed", confidence

    def preferences(self, scene_id: str) -> dict[str, float]:
        result: dict[str, float] = {}
        for item in self.relationships.values():
            if item["scene_id"] != scene_id or item["support"] < 2 or item["confidence"] < .65:
                continue
            candidate = item["candidate_id"]
            result[candidate] = max(result.get(candidate, 0.0),
                                   min(.25, float(item["confidence"]) * .25))
        return result


class TemporalVisualMemory:
    """Stores metadata for every observation and a bounded set of useful screenshots."""

    def __init__(self, *, recent_limit: int = 12, representative_limit: int = 12,
                 effects_limit: int = 80):
        if recent_limit < 1 or representative_limit < 1 or effects_limit < 1:
            raise ValueError("memory limits must be positive")
        self.recent_limit = recent_limit
        self.representative_limit = representative_limit
        self.effects_limit = effects_limit
        self._recent: deque[VisualMemoryItem] = deque(maxlen=recent_limit)
        self._representative: list[VisualMemoryItem] = []
        self._effects: deque[ActionEffect] = deque(maxlen=effects_limit)
        self._execution_history: deque[dict[str, Any]] = deque(maxlen=effects_limit * 4)
        self._last: VisualMemoryItem | None = None
        self._last_observed_scene: str | None = None
        self._seen_event_ids: set[str] = set()
        self._seen_order: deque[str] = deque(maxlen=10_000)
        self.last_batch_effects: list[ActionEffect] = []
        self.action_effect_relationships = ActionEffectRelationshipMemory()
        self._last_entity_snapshot: dict[str, dict[str, Any]] = {}

    def _remember_id(self, value: str) -> bool:
        if value in self._seen_event_ids:
            return False
        if len(self._seen_order) == self._seen_order.maxlen:
            self._seen_event_ids.discard(self._seen_order[0])
        self._seen_order.append(value)
        self._seen_event_ids.add(value)
        return True

    @staticmethod
    def _fingerprint(path: Path) -> str:
        try:
            with Image.open(path) as image:
                image = image.convert("L").resize((9, 8))
                pixels = [image.getpixel((x, y)) for y in range(8) for x in range(9)]
            bits = 0
            for row in range(8):
                for col in range(8):
                    bits = (bits << 1) | int(pixels[row * 9 + col] > pixels[row * 9 + col + 1])
            return f"{bits:016x}"
        except (OSError, ValueError):
            return "missing"

    def clear(self) -> None:
        self._recent.clear()
        self._representative.clear()
        self._effects.clear()
        self._execution_history.clear()
        self._last = None
        self._last_observed_scene = None
        self._seen_event_ids.clear()
        self._seen_order.clear()
        self.last_batch_effects.clear()
        self.action_effect_relationships.reset()
        self._last_entity_snapshot.clear()

    def mark_strategically_relevant(self, observation_id: str) -> None:
        """Pin a bounded representative screenshot used to start a VLM strategy request."""
        item = next((value for value in reversed(self._recent)
                    if value.observation_id == observation_id), None)
        if item is None:
            item = next((value for value in reversed(self._representative)
                         if value.observation_id == observation_id), None)
        if item is None:
            return
        marked = replace(item, strategically_relevant=True)
        self._recent = deque((marked if x.observation_id == observation_id else x
                              for x in self._recent), maxlen=self.recent_limit)
        for index, existing in enumerate(self._representative):
            if existing.observation_id == observation_id:
                self._representative[index] = marked
                return
        self._representative.append(marked)
        if len(self._representative) > self.representative_limit:
            removable = next((i for i, value in enumerate(self._representative)
                              if not value.strategically_relevant and i != 0), None)
            if removable is None:
                removable = next((i for i, value in enumerate(self._representative)
                                  if not value.strategically_relevant), 0)
            self._representative.pop(removable)

    def observe(self, observation: HarnessObservation, *, visual_features: Any = None,
                require_dispatched_input: bool = False,
                entities: list[dict[str, Any]] | None = None) -> ActionEffect | None:
        self.last_batch_effects = []
        if observation.screenshot_path is None and observation.visual_frame is None:
            return None
        screenshot_path = observation.screenshot_archive_path or observation.screenshot_path
        if screenshot_path is None and observation.visual_frame is not None:
            screenshot_path = Path("memory") / observation.visual_frame.episode_id / str(observation.visual_frame.frame_id)
        if observation.visual_frame is None and not Path(screenshot_path).is_file():
            # A missing/corrupt frame is not evidence of success or stagnation.
            return None
        fingerprint = (hashlib.sha256(observation.visual_frame.grayscale_160x120).hexdigest()[:16]
                       if observation.visual_frame is not None else self._fingerprint(Path(screenshot_path)))
        if fingerprint == "missing":
            return None
        current = VisualMemoryItem(
            t=observation.t,
            observation_id=observation.observation_id or f"step:{observation.step_index}",
            captured_at_monotonic_s=observation.captured_at_monotonic_s,
            screenshot=Path(screenshot_path),
            scene_id=observation.scene_id,
            fingerprint=fingerprint,
        )
        previous = self._last
        current_entities = {str(row.get("track_id")): dict(row) for row in (entities or ())
                            if isinstance(row, dict) and row.get("track_id") and
                            float(row.get("confidence", 0.0)) >= .6 and
                            int(row.get("missed_observations", 0)) == 0}
        effect = None
        if previous is not None:
            outcome = observation.action_outcome or ActionOutcome()
            for event in outcome.execution_events:
                event_id = str(event.get("event_id") or (
                    f"{event.get('execution_id')}:{event.get('state')}:{event.get('completed_at_monotonic_s', event.get('started_at_monotonic_s', event.get('scheduled_at_monotonic_s')))}"))
                if self._remember_id(event_id):
                    self._execution_history.append({**event, "event_id": event_id,
                                                    "observation_interval": observation.observation_id})
            changed = current.fingerprint != previous.fingerprint
            dispatches = []
            capture_s = observation.captured_at_monotonic_s
            executions_by_id = {str(item.get("execution_id")): item
                for item in outcome.execution_events if item.get("execution_id")}
            for event in outcome.input_events:
                stamp = next((event.get(name) for name in ("input_dispatch_monotonic_s",
                    "dispatch_monotonic_s", "dispatched_at_monotonic_s")
                    if isinstance(event.get(name), (int, float))), None)
                if stamp is not None and capture_s is not None and stamp <= capture_s:
                    execution = executions_by_id.get(str(event.get("execution_id")), {})
                    dispatches.append({**execution, **event})
            for event in outcome.execution_events:
                if not (event.get("held_keys") or event.get("held_buttons")):
                    continue
                stamp = event.get("started_at_monotonic_s")
                if stamp is not None and capture_s is not None and stamp <= capture_s:
                    dispatches.append(dict(event))
            entity_changes, causal_status, causal_confidence = self.action_effect_relationships.observe(
                previous=self._last_entity_snapshot, current=current_entities,
                dispatches=dispatches, scene_id=str(observation.scene_id or "unknown"),
                timestamp_uncertain=observation.capture_timestamp_uncertain)
            scene_changed = bool(current.scene_id and previous.scene_id and
                                current.scene_id != previous.scene_id)
            if not scene_changed and self._last_observed_scene is not None:
                scene_changed = bool(observation.scene_id and
                                     observation.scene_id != self._last_observed_scene)
            if not require_dispatched_input:
                effect = ActionEffect(
                    observation_id=previous.observation_id, t=observation.t,
                    actions=outcome.actions, completed=outcome.completed,
                    errors=outcome.errors, visual_change=changed,
                    scene_changed=scene_changed,
                    assessment=("failed" if outcome.errors or outcome.program_status == "interrupted"
                                else "changed" if changed else "stagnant"),
                    program_status=outcome.program_status,
                    program_reason=outcome.program_reason,
                    input_events=outcome.input_events,
                    episode_id=observation.episode_id, scene_id=observation.scene_id,
                )
                self._effects.append(effect)
                self.last_batch_effects.append(effect)
            else:
                effect = None
            actual_by_execution: dict[str, list[dict[str, Any]]] = {}
            for event in outcome.input_events:
                execution_id = event.get("execution_id")
                event_id = event.get("event_id")
                if not execution_id or (event_id and str(event_id) in self._seen_event_ids):
                    continue
                if event_id:
                    self._remember_id(str(event_id))
                actual_by_execution.setdefault(str(execution_id), []).append(event)
            latest_by_execution: dict[str, dict[str, Any]] = {}
            for execution in outcome.execution_events:
                identifier = str(execution.get("execution_id") or "")
                if identifier:
                    latest_by_execution[identifier] = execution
            executions = list(latest_by_execution.values())
            if require_dispatched_input and visual_features is None:
                actual_by_execution.clear()
                executions.clear()
            if not executions and actual_by_execution:
                executions = [{"execution_id": execution_id, "state": "running"}
                              for execution_id in actual_by_execution]
            for execution in executions:
                execution_id = str(execution.get("execution_id") or "")
                actual_events = actual_by_execution.get(execution_id, [])
                held = execution.get("held_keys") or execution.get("held_buttons") or ()
                actual_input = bool(actual_events or held)
                if not execution_id or not actual_input:
                    continue
                interval_id = f"{observation.observation_id}:{execution_id}"
                if not self._remember_id(interval_id):
                    continue
                state = str(execution.get("state") or "running")
                error = execution.get("error")
                failed = state in {"failed", "cancelled", "cancelled_before_dispatch"} or bool(error)
                assessment = "failed" if failed else (
                    "changed" if changed and visual_features is not None and
                    visual_features.changed_fraction >= 0.01 else
                    "stagnant" if visual_features is not None and
                    visual_features.changed_fraction <= 0.002 else "changed")
                motion = ((float(visual_features.motion_x), float(visual_features.motion_y))
                          if visual_features is not None else None)
                original_context = execution.get("context_key") or execution.get("candidate_context_key")
                if not original_context and visual_features is not None:
                    original_context = (("moving" if visual_features.difference > 0.03 else "quiet")
                        + (":novel" if getattr(visual_features, "novelty", 0.0) > 0.2 else ":familiar"))
                candidate_id = str(execution.get("candidate_id") or "")
                target_id = execution.get("target_id")
                if target_id is None and candidate_id.startswith("action:semantic:"):
                    semantic_key = candidate_id.removeprefix("action:semantic:")
                    target_id = semantic_key.split(":", 1)[1] if ":" in semantic_key else semantic_key
                effect = ActionEffect(
                    observation_id=previous.observation_id, t=observation.t,
                    actions=tuple(execution.get("actions", outcome.actions)),
                    completed=state == "completed", errors=((str(error),) if error else outcome.errors),
                    visual_change=changed, scene_changed=scene_changed, assessment=assessment,
                    program_status=state, program_reason=execution.get("completion_status"),
                    input_events=tuple(actual_events), episode_id=observation.episode_id,
                    scene_id=observation.scene_id,
                    context_key=str(original_context or "unknown"),
                    controller_id=execution.get("controller_id"),
                    candidate_id=execution.get("candidate_id"), execution_id=execution_id,
                    actual_input=actual_input,
                    changed_pixel_fraction=(float(visual_features.changed_fraction)
                                            if visual_features is not None else None),
                    frame_difference=(float(visual_features.difference)
                                      if visual_features is not None else None),
                    estimated_movement=motion,
                    objective_progress=None,
                    trial_id=(str(execution.get("trial_id") or execution.get("candidate_trial_id") or "") or None),
                    objective_id=(str(execution.get("objective_id") or "") or None),
                    target_id=(str(target_id or "") or None),
                    causal_status=causal_status,
                    attribution_confidence=causal_confidence,
                    entity_changes=tuple(entity_changes),
                    source_capture_timestamp=(previous.captured_at_monotonic_s if previous else None),
                    post_observation_id=current.observation_id,
                    post_capture_timestamp=observation.captured_at_monotonic_s,
                    physical_dispatch_ids=tuple(str(item.get("physical_dispatch_id") or
                        item.get("event_id")) for item in dispatches
                        if item.get("physical_dispatch_id") or item.get("event_id")),
                    pre_entities=tuple(self._last_entity_snapshot.values()),
                    post_entities=tuple(current_entities.values()),
                )
                self._effects.append(effect)
                self.last_batch_effects.append(effect)
        # Attach the actually executed action to the next visual record.
        actual_actions = observation.action_outcome.actions if observation.action_outcome else ()
        current = replace(current, actions=tuple(actual_actions))
        self._recent.append(current)
        is_transition = bool(previous is None or (observation.scene_id and
                                                  observation.scene_id != previous.scene_id))
        is_novel = previous is None or current.fingerprint != previous.fingerprint
        # Keep scene boundaries and a periodic novelty sample, capped independently.
        if is_transition or (is_novel and (not self._representative or
                observation.t - self._representative[-1].t >= 5.0)):
            self._representative.append(current)
            if len(self._representative) > self.representative_limit:
                # Preserve the episode's initial image and newest strategic landmarks.
                self._representative.pop(1 if len(self._representative) > 1 else 0)
        self._last = current
        self._last_entity_snapshot = current_entities
        self._last_observed_scene = observation.scene_id
        return effect

    def selected(self, *, max_images: int = 8) -> list[VisualMemoryItem]:
        if max_images <= 0:
            return []
        candidates = list(self._representative) + list(self._recent)
        unique: dict[tuple[str, str], VisualMemoryItem] = {}
        for item in candidates:
            unique[(item.observation_id, str(item.screenshot))] = item
        items = sorted(unique.values(), key=lambda item: item.t)
        if len(items) <= max_images:
            return items
        # Recency covers current motion; evenly spaced representatives cover longer play.
        relevant = [item for item in items if item.strategically_relevant]
        chosen = relevant[-min(2, max_images):] + items[-min(3, max_images):]
        deduped: dict[tuple[str, str], VisualMemoryItem] = {
            (x.observation_id, str(x.screenshot)): x for x in chosen
        }
        chosen = list(deduped.values())[-max_images:]
        chosen_keys = {(x.observation_id, str(x.screenshot)) for x in chosen}
        for i in range(max(0, max_images - len(chosen))):
            index = round(i * (len(items) - 1) / max(1, max_images - 1))
            item = items[index]
            key = (item.observation_id, str(item.screenshot))
            if key not in chosen_keys:
                chosen.append(item)
                chosen_keys.add(key)
        return sorted(chosen, key=lambda item: item.t)[-max_images:]

    def _context_entries(self, *, max_images: int, max_effects: int,
                          excluded: set[Path] | None = None) -> list[ContextEntry]:
        out: list[ContextEntry] = []
        excluded = excluded or set()
        items = [item for item in self.selected(max_images=max_images)
                 if item.screenshot not in excluded]
        for item in items:
            out.append(ContextEntry(type="text", role="user", field="temporal_frame",
                                    text=f"Historical observation {item.observation_id}, t={item.t:.2f}s; strategically_relevant={item.strategically_relevant}; actions={json.dumps(item.actions)}"))
            out.append(ContextEntry(type="image", role="user", field="temporal_frame",
                                    image_path=str(item.screenshot)))
        effects = list(self._effects)[-max_effects:]
        if effects:
            out.append(ContextEntry(type="text", role="user", field="action_effect_history",
                                    text="Recent actual action effects: " + json.dumps([
                                        {"observation_id": e.observation_id, "t": round(e.t, 2),
                                         "actions": e.actions, "completed": e.completed,
                                         "errors": e.errors, "visual_change": e.visual_change,
                                         "scene_changed": e.scene_changed,
                                         "program_status": e.program_status,
                                         "program_reason": e.program_reason,
                                         "input_events": [{key: event.get(key) for key in (
                                             "event_id", "execution_id", "event", "key", "button_name",
                                             "client_x", "client_y", "input_dispatch_monotonic_s")
                                             if key in event} for event in e.input_events],
                                         "assessment": e.assessment,
                                         "episode_id": e.episode_id, "scene_id": e.scene_id,
                                         "context_key": e.context_key,
                                         "controller_id": e.controller_id,
                                         "candidate_id": e.candidate_id,
                                         "execution_id": e.execution_id,
                                         "trial_id": e.trial_id,
                                         "objective_id": e.objective_id,
                                         "target_id": e.target_id,
                                         "actual_input": e.actual_input,
                                         "changed_pixel_fraction": e.changed_pixel_fraction,
                                         "frame_difference": e.frame_difference,
                                         "estimated_movement": e.estimated_movement,
                                         "objective_progress": e.objective_progress}
                                        for e in effects], ensure_ascii=False)))
        executions = list(self._execution_history)[-max_effects * 3:]
        if executions:
            out.append(ContextEntry(type="text", role="user", field="action_execution_history",
                                    text="Execution lifecycle, including scheduled and undispatched actions: " +
                                    json.dumps([{key: event.get(key) for key in (
                                        "event_id", "execution_id", "parent_execution_id",
                                        "controller_id", "candidate_id", "source_observation_id",
                                        "action", "state", "scheduled_at_monotonic_s",
                                        "started_at_monotonic_s", "completed_at_monotonic_s",
                                        "completion_status", "duration_s", "error") if key in event}
                                        for event in executions], ensure_ascii=False, default=str)))
        return out

    def context_entries(self, *, max_images: int = 8, max_effects: int = 12) -> list[ContextEntry]:
        return self._context_entries(max_images=max_images, max_effects=max_effects)

    def historical_context(self, current_path: Path, *, current_archive_path: Path | None = None,
                           max_images: int = 8,
                           max_effects: int = 12) -> list[ContextEntry]:
        """Context to add beside the request's current screenshot, without duplicating it."""
        excluded = {current_path}
        if current_archive_path is not None:
            excluded.add(current_archive_path)
        return self._context_entries(max_images=max_images, max_effects=max_effects,
                                     excluded=excluded)

    @staticmethod
    def hash_distance(left: str, right: str) -> float:
        if left == "missing" or right == "missing" or len(left) != len(right):
            return 1.0
        return (int(left, 16) ^ int(right, 16)).bit_count() / (len(left) * 4)

    def summary(self, limit: int = 12) -> dict[str, Any]:
        effects = list(self._effects)[-limit:]
        result = {"observations_retained": len(self._recent),
                "representative_screenshots": len(self._representative),
                "effects": [{"actions": e.actions, "assessment": e.assessment,
                             "visual_change": e.visual_change, "scene_changed": e.scene_changed,
                             "program_status": e.program_status, "program_reason": e.program_reason,
                             "input_events": e.input_events}
                            for e in effects]}
        if self._execution_history:
            result["execution_events"] = list(self._execution_history)[-limit:]
        return result


__all__ = ["ActionEffect", "TemporalVisualMemory", "VisualMemoryItem"]
