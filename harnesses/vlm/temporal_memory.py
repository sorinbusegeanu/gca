"""Bounded, episode-local visual and action-effect memory for hybrid agents."""

from __future__ import annotations

import json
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
        self._last: VisualMemoryItem | None = None
        self._last_observed_scene: str | None = None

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
        self._last = None
        self._last_observed_scene = None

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

    def observe(self, observation: HarnessObservation) -> ActionEffect | None:
        if observation.screenshot_path is None:
            return None
        screenshot_path = observation.screenshot_archive_path or observation.screenshot_path
        current = VisualMemoryItem(
            t=observation.t,
            observation_id=observation.observation_id or f"step:{observation.step_index}",
            screenshot=Path(screenshot_path),
            scene_id=observation.scene_id,
            fingerprint=self._fingerprint(Path(screenshot_path)),
        )
        previous = self._last
        effect = None
        if previous is not None and observation.action_outcome is not None:
            outcome = observation.action_outcome
            changed = current.fingerprint != previous.fingerprint
            scene_changed = bool(current.scene_id and previous.scene_id and
                                current.scene_id != previous.scene_id)
            if not scene_changed and self._last_observed_scene is not None:
                scene_changed = bool(observation.scene_id and
                                     observation.scene_id != self._last_observed_scene)
            effect = ActionEffect(
                observation_id=previous.observation_id,
                t=observation.t,
                actions=outcome.actions,
                completed=outcome.completed,
                errors=outcome.errors,
                visual_change=changed,
                scene_changed=scene_changed,
                assessment=("failed" if outcome.errors or outcome.program_status == "interrupted"
                           else "changed" if changed else "stagnant"),
                program_status=outcome.program_status,
                program_reason=outcome.program_reason,
                input_events=outcome.input_events,
            )
            self._effects.append(effect)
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

    def context_entries(self, *, max_images: int = 8, max_effects: int = 12) -> list[ContextEntry]:
        out: list[ContextEntry] = []
        items = self.selected(max_images=max_images)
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
                                         "input_events": e.input_events,
                                         "assessment": e.assessment}
                                        for e in effects], ensure_ascii=False)))
        return out

    def historical_context(self, current_path: Path, *, current_archive_path: Path | None = None,
                           max_images: int = 8,
                           max_effects: int = 12) -> list[ContextEntry]:
        """Context to add beside the request's current screenshot, without duplicating it."""
        out: list[ContextEntry] = []
        excluded = {current_path}
        if current_archive_path is not None:
            excluded.add(current_archive_path)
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
                                         "assessment": e.assessment}
                                        for e in effects], ensure_ascii=False)))
        return out

    def summary(self, limit: int = 12) -> dict[str, Any]:
        effects = list(self._effects)[-limit:]
        return {"observations_retained": len(self._recent),
                "representative_screenshots": len(self._representative),
                "effects": [{"actions": e.actions, "assessment": e.assessment,
                             "visual_change": e.visual_change, "scene_changed": e.scene_changed,
                             "program_status": e.program_status, "program_reason": e.program_reason,
                             "input_events": e.input_events}
                            for e in effects]}


__all__ = ["ActionEffect", "TemporalVisualMemory", "VisualMemoryItem"]
