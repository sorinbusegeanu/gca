"""V4 observation-to-native-action gameplay loop."""
from __future__ import annotations

import asyncio
import csv
import io
import json
import math
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Mapping

from PIL import Image, ImageOps

from harnesses.actions import ActionPlan
from harnesses.base import Decision
from agents._gcav4.behaviour import combine_scores
from agents._gcav4.start_restart import StartRestart, _classify_lifecycle, _ground_ocr_button_labels_in_visual_rectangles


class GcaV4GameplayMixin:
    """Coordinate current-frame perception, native controls, and async V8 strategy."""

    def _initialize_configuration(self, config: Mapping[str, Any]) -> None:
        self._strategic_interval_s = max(1.0, float(config.get("gcav4_strategy_interval_s", 10)))
        self._strategic_initial_wait_s = 0.0
        self._strategic_screenshot_frequency_s = 0.6
        self._guidance_weight = max(0.0, float(config.get("gcav4_guidance_weight", 2.4)))
        self._tesseract_executable = shutil.which("tesseract")
        self._objective_indicators: list[dict[str, Any]] = []
        self._gameplay_plan = ""
        self._score_context_generation = 0
        self._last_score = None
        self._last_measurements = None
        self._last_arm = None
        self._last_observation_id = None
        self._lifecycle_state = "unknown"
        self._ocr_task = None
        self._ocr_source = None
        self._ocr_results: dict[str, dict[str, Any]] = {}
        self._ocr_image = None
        self._last_ocr_submitted_at = float("-inf")
        self._metrics = {}

    def _reset_episode_state(self) -> None:
        self.strategy = getattr(self, "strategy", None)
        self._initialize_configuration(getattr(self, "_config", {}))
        from .cpu import NotebookExplorer
        self.explorer = NotebookExplorer(seed=int(getattr(self, "_explorer_seed", 7)))
        self.behaviour = getattr(self, "behaviour", None)
        from .behaviour import BehaviourController
        self.behaviour = BehaviourController()
        self._start_restart = StartRestart(asynchronous_ocr=True)

    def _activate_episode(self, context, game, player_context) -> None:
        controls = getattr(getattr(game, "player", None), "controls", None)
        keys = {str(key) for key in (getattr(controls, "allowed_keys", ()) or ())}
        keys.update(str(key) for key in (getattr(controls, "lifecycle_keys", ()) or ()))
        keys.update(str(key) for key in (getattr(controls, "start_keys", ()) or ()))
        keys.update(str(key) for key in (getattr(controls, "restart_keys", ()) or ()))
        self._allowed_keys = keys
        self._allow_mouse = bool(getattr(controls, "allow_clicks", True))
        info = {"controls": str(getattr(player_context, "control_notes", "") or ""),
                "description": str(getattr(game, "game_rules", None) or
                                    getattr(game, "description", "") or ""),
                "width": int(getattr(game, "width", 1280) or 1280),
                "height": int(getattr(game, "height", 720) or 720)}
        self._game_info = info
        self.explorer.reset_game(info, allowed_keys=keys, allow_mouse=self._allow_mouse)
        self._start_restart = StartRestart(asynchronous_ocr=True)
        self._ocr_results.clear()
        self._ocr_task = self._ocr_source = None

    @staticmethod
    def _tesseract(image_bytes: bytes, executable: str) -> dict[str, Any]:
        """Recognize lifecycle text and word boxes from one screenshot."""
        # Game art can cover most of the screen with texture. Binary contrast
        # keeps the sparse lifecycle text while making full-frame TSV fast.
        with Image.open(io.BytesIO(image_bytes)) as source:
            width, height = source.size
            prepared = ImageOps.autocontrast(source.convert("L")).point(
                lambda value: 255 if value > 160 else 0)
            buffer = io.BytesIO()
            prepared.save(buffer, format="PNG")
            ocr_bytes = buffer.getvalue()
        completed = subprocess.run([executable, "stdin", "stdout", "--psm", "6",
            "-c", "tessedit_create_tsv=1"],
            input=ocr_bytes, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=3.0, check=False)
        if completed.returncode:
            raise RuntimeError(completed.stderr.decode("utf-8", "replace")[:250])
        rows = csv.DictReader(io.StringIO(completed.stdout.decode("utf-8", "replace")),
                              delimiter="\t")
        boxes, words = [], []
        for row in rows:
            text = (row.get("text") or "").strip()
            if not text:
                continue
            try:
                x, y, w, h = (int(row[name]) for name in ("left", "top", "width", "height"))
            except (ValueError, TypeError, KeyError):
                continue
            words.append(text)
            boxes.append((text, (x, y, x + w, y + h)))
        grounded = _ground_ocr_button_labels_in_visual_rectangles(boxes, image_bytes)
        recognition = _classify_lifecycle(" ".join(words), grounded, (width, height))
        return {"state": recognition.state, "text": recognition.text,
            "button_coordinates_normalized": list(recognition.button) if recognition.button else None,
            "button_regions_normalized": [{"label": label, "bbox": list(box)}
                for label, box in recognition.button_regions_normalized],
            "start_key": recognition.start_key, "restart_key": recognition.restart_key}

    def _submit_lifecycle_ocr(self, observation, image: bytes) -> None:
        if self._ocr_task is not None and not self._ocr_task.done():
            return
        if not self._tesseract_executable:
            return
        if float(observation.t) - self._last_ocr_submitted_at < 1.0:
            return
        self._last_ocr_submitted_at = float(observation.t)
        source_id = str(getattr(observation, "observation_id", "") or f"t:{observation.t}")
        self._ocr_source = source_id
        self._ocr_image = bytes(image)
        self._emit_debug_event("gcav4.lifecycle_ocr", {"state": "started",
            "source_observation_id": source_id, "backend": "tesseract"})
        self._ocr_task = asyncio.create_task(asyncio.to_thread(
            self._tesseract, bytes(image), self._tesseract_executable),
            name="gcav4-tesseract-lifecycle")

    def _harvest_lifecycle_ocr(self) -> None:
        task = self._ocr_task
        if task is None or not task.done():
            return
        source, self._ocr_source = self._ocr_source, None
        source_image, self._ocr_image = self._ocr_image, None
        self._ocr_task = None
        try:
            result = task.result()
            self._ocr_results[str(source)] = {"lifecycle": result,
                "source_image_bytes": source_image, "source_observation_id": str(source)}
            while len(self._ocr_results) > 8:
                self._ocr_results.pop(next(iter(self._ocr_results)))
            self._emit_debug_event("gcav4.lifecycle_ocr", {"state": "completed",
                "recognized_state": result.get("state"),
                "source_observation_id": source, "lifecycle": result})
        except Exception as exc:
            self._emit_debug_event("gcav4.lifecycle_ocr", {"state": "failed",
                "source_observation_id": source, "error": f"{type(exc).__name__}: {exc}"[:250]})

    async def _decide_native(self, observation):
        image = observation.image_bytes
        if image is None and observation.screenshot_path:
            image = observation.screenshot_path.read_bytes()
        image = bytes(image or b"")
        if not image:
            return self._decision(None, "empty_observation")
        self._viewport = (int((observation.public_info or {}).get("width", 1280)),
                          int((observation.public_info or {}).get("height", 720)))
        self._harvest_lifecycle_ocr()
        self._submit_lifecycle_ocr(observation, image)
        source_id = str(getattr(observation, "observation_id", "") or "")
        ocr = next(reversed(self._ocr_results.values()), None)
        previous = self._last_native_action
        physical = _physical_status(observation)
        lifecycle = self._start_restart.observe(image,
            elapsed_s=float(observation.t), observation_id=source_id or None,
            instructions=str(self._game_info.get("controls", "") or "") + " " +
                str(self._game_info.get("description", "") or ""),
            allowed_keys=tuple(self._allowed_keys),
            lifecycle_keys=tuple(self._lifecycle_keys),
            start_keys=tuple(self._start_keys), restart_keys=tuple(self._restart_keys),
            allow_mouse=self._allow_mouse,
            previous_execution_status=physical,
            previous_script_id=None,
            previous_execution_attempt_id=getattr(previous, "attempt_id", None),
            previous_execution_pending=physical in {"pending", "running"},
            lifecycle_ocr=ocr.get("lifecycle") if ocr else None,
            lifecycle_ocr_observation_id=ocr.get("source_observation_id") if ocr else None,
            lifecycle_ocr_image_bytes=ocr.get("source_image_bytes") if ocr else None)
        self._lifecycle_state = lifecycle.state
        active = lifecycle.state not in {"start", "restart"} and not lifecycle.owns_input
        self._harvest_strategic_response(observation)
        self._publish_strategic_scheduler_snapshot(observation, active_gameplay=active)
        if lifecycle.action is not None:
            chosen = _lifecycle_action(lifecycle.action, self._viewport)
            self._last_native_action = lifecycle
            return self._decision(chosen, "lifecycle_recovery")
        if not active:
            self._last_native_action = None
            return self._decision(None, "lifecycle_wait")

        cpu_observation = type("CpuObservation", (), {"image": image,
            "elapsed_s": float(observation.t), "info": {**self._game_info,
                **(observation.public_info or {})},
            "last_action": getattr(observation, "previous_result", None) or {},
            "observation_id": source_id})()
        outcome = self.behaviour.observe(image, float(observation.t),
            previous_step=previous.get("step") if isinstance(previous, Mapping) else None,
            physical=physical)
        if outcome is not None:
            self._emit_debug_event("gca_v4.behaviour", {"state": "outcome", **outcome,
                "source_observation_id": source_id})
        self.explorer.observe(cpu_observation, reward_eligible=True,
            cumulative_score=self._last_score,
            action_had_input=bool(previous and previous.get("action")))
        if self.behaviour.settling:
            chosen_arm = self.explorer.arm or ("idle",)
            arm_scores = {chosen_arm: 1.0}
        else:
            arm_scores = self._ucb_scores()
            chosen_arm = self.behaviour_choice(arm_scores)
        native = _arm_action(chosen_arm, self.explorer, self._game_info, self._viewport)
        step, _, _, kinds = self.behaviour.evaluate(_action_step(native), self.behaviour.targets())
        native = _merge_behaviour(native, step)
        self._last_arm = chosen_arm
        self.explorer.arm = chosen_arm
        self._last_observation_id = source_id
        self._last_native_action = {"step": step, "action": native}
        if native:
            self.behaviour.dispatched(step, kinds)
            self.explorer.record_execution_attempt(source_id or str(observation.t), chosen_arm)
        self._emit_debug_event("gcav4.action_selection", {
            "mechanism": "ucb_plus_behaviour" if self.behaviour.strategy else "ucb",
            "arm": list(chosen_arm), "player_located": self.behaviour.player is not None,
            "localization_source": self.behaviour.localization_source,
            "target_count": sum(len(row[2]) for row in self.behaviour.visible),
            "behaviours": list(kinds), "action": native,
            "observation_id": source_id})
        targets = self.behaviour.targets()
        self._emit_debug_event("gca_v4.behaviour", {"state": "guided" if kinds else "exploring",
            "player_located": self.behaviour.player is not None,
            "localization_source": self.behaviour.localization_source,
            "target_located": bool(targets),
            "targets": [{"kind": kind, "id": obj.id, "point": obj.point}
                        for kind, _, obj in targets], "guided_behaviours": list(kinds),
            "guidance_weight": getattr(self, "_last_guidance_weight", 0.0),
            "source_observation_id": source_id})
        return self._decision(native, "behaviour_guidance" if kinds else "ucb_exploration")

    def _ucb_scores(self):
        total = sum(self.explorer.execution_counts.values()) + 1.0
        scores = {}
        arms = [arm for arm in self.explorer.arms if arm != ("idle",)] or [("idle",)]
        for arm in arms:
            reward, updates = self.explorer.stats.get(arm, (0.0, 0.0))
            count = self.explorer.execution_counts.get(arm, 0.0)
            mean = reward / updates if updates else 1.0
            scores[arm] = mean + .9 * math.sqrt(math.log(total + 1) / (count + .5))
        return scores or {("idle",): 1.0}

    def behaviour_choice(self, scores):
        controller = self.behaviour
        baseline = max(scores, key=scores.get)
        if controller.strategy is None or controller.player is None:
            return baseline
        targets = controller.targets()
        behaviour_scores, proposals, confidence = {}, {}, 0.0
        for arm in scores:
            step = _arm_step(arm, self.explorer, self._game_info, self._viewport)
            proposed, score, quality, kinds = controller.evaluate(step, targets)
            behaviour_scores[arm] = score
            proposals[arm] = proposed, kinds
            confidence = max(confidence, quality)
        reliability = (sum(controller.reliability.values()) / len(controller.reliability)
                       if controller.reliability else 0.7)
        weight = self._guidance_weight * confidence * max(0.2, min(1.0, reliability))
        selected = combine_scores(scores, behaviour_scores, weight)
        self._last_guidance_weight = weight
        return selected

    def _decision(self, action, note):
        from harnesses.actions import ActionPlan
        canonical = None
        if action:
            if action.get("buttons") and not action.get("keys"):
                canonical = {"action": "click", "x": int(action.get("x", 0)),
                    "y": int(action.get("y", 0)), "button": action["buttons"][0],
                    "duration": float(action.get("duration_ms", 100)) / 1000}
            elif action.get("keys") or action.get("buttons"):
                canonical = {"action": "press_keys", "keys": list(action.get("keys", ())),
                    "buttons": list(action.get("buttons", ())),
                    "duration": float(action.get("duration_ms", 200)) / 1000,
                    **({"x": int(action["x"]), "y": int(action["y"])}
                       if action.get("x") is not None and action.get("y") is not None else {})}
        return type("V4Decision", (), {"controller_id": self.backend,
            "decision": Decision(plan=ActionPlan(actions=[canonical] if canonical else []), note=note,
                provider_metadata={"agent_version": "V4.0.1", "source": note})})()

    def _apply_strategic_measurements(self, parsed, source, observation):
        old = self._last_score
        old_measurements = self._last_measurements or {}
        score = parsed.get("score")
        reward = 0.0
        if isinstance(score, (int, float)) and math.isfinite(float(score)):
            score = float(score)
            self._last_score = score
            if old is not None and score != old and self._last_arm in self.explorer.arms:
                reward += max(-1.0, min(1.0, (score - old) / max(1.0, abs(old), abs(score))))
        prior_values = {row.get("name"): row.get("value") for row in
            old_measurements.get("indicator_values", ()) if isinstance(row, Mapping)}
        semantics = {row["name"]: row.get("reward_semantics", {}) for row in
            self._objective_indicators if isinstance(row, Mapping) and row.get("name")}
        for row in parsed.get("indicator_values", ()):
            if not isinstance(row, Mapping) or not isinstance(row.get("value"), (int, float)):
                continue
            prior = prior_values.get(row.get("name"))
            if not isinstance(prior, (int, float)):
                continue
            direction = str(semantics.get(row.get("name"), {}).get("direction", "increase"))
            delta = float(row["value"]) - float(prior)
            if direction == "decrease":
                delta = -delta
            elif direction == "maintain":
                delta = 0.0 if delta == 0 else -abs(delta)
            reward += max(-0.35, min(0.35, delta / max(1.0, abs(float(prior)), abs(float(row["value"])))))
        old_failures = set(old_measurements.get("gameplay_failures", ()) or ())
        new_failures = set(parsed.get("gameplay_failures", ()) or ()) - old_failures
        if new_failures:
            reward -= min(0.5, 0.15 * len(new_failures))
        if reward and self._last_arm in self.explorer.arms:
            self.explorer._credit_arm(self._last_arm, max(-1.0, min(1.0, reward)))
        self._objective_indicators = parsed.get("objective_indicators", self._objective_indicators)
        self._last_measurements = {key: parsed.get(key) for key in
            ("score", "indicator_values", "gameplay_failures")}
        if parsed.get("gameplay_plan"):
            self._gameplay_plan = parsed["gameplay_plan"]

    def _emit_debug_event(self, event_type, payload):
        writer = getattr(self, "debug_dump_writer", None)
        if writer is not None:
            writer.submit_event(event_type, dict(payload), elapsed_s=float(
                getattr(self, "_last_observation_time", 0.0)))
        if self._trace_writer is not None:
            self._trace_writer.emit(event_type, dict(payload), elapsed_s=float(
                getattr(self, "_last_observation_time", 0.0)), critical=False)


def _physical_status(observation):
    outcome = getattr(observation, "action_outcome", None)
    if outcome is None:
        return None
    status = getattr(outcome, "program_status", None)
    if status:
        return {"success": "completed", "complete": "completed", "completed": "completed",
                "failed": "failed", "error": "error", "running": "pending"}.get(
                    str(status).casefold(), str(status).casefold())
    return "completed" if bool(getattr(outcome, "completed", False)) else "failed"


def _arm_step(arm, explorer, info, viewport):
    if not arm or arm[0] == "idle":
        return {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": 200}
    keys, buttons, point = [], [], None
    if arm[0] == "keys":
        keys = list(arm[1])
    elif arm[0] in {"click", "fire", "firekey"}:
        raw = arm[1]
        point = (float(raw[0]), float(raw[1]))
        if arm[0] == "firekey":
            keys = [str(raw[2])]
        buttons = [str(arm[2]) if len(arm) > 2 else "left"]
    x, y = point if point else (None, None)
    return {"keys": keys, "mouse_buttons": buttons,
            "mouse_position": [x, y] if x is not None else None,
            "wheel": 0, "duration_ms": 200}


def _action_step(action):
    if not action:
        return {"keys": [], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 200}
    return {"keys": list(action.get("keys", ())),
        "mouse_buttons": list(action.get("buttons", ())),
        "mouse_position": ([action["x"] / 1280, action["y"] / 720]
            if action.get("x") is not None and action.get("y") is not None else None),
        "wheel": 0, "duration_ms": action.get("duration_ms", 200)}


def _arm_action(arm, explorer, info, viewport):
    step = _arm_step(arm, explorer, info, viewport)
    action = {"keys": step["keys"], "duration_ms": step["duration_ms"]}
    if step["mouse_buttons"]:
        action["buttons"] = step["mouse_buttons"]
    if step["mouse_position"]:
        action["x"] = int(step["mouse_position"][0] * viewport[0])
        action["y"] = int(step["mouse_position"][1] * viewport[1])
    return action if action["keys"] or action.get("buttons") else None


def _merge_behaviour(action, step):
    if not action:
        action = {}
    merged = dict(action)
    merged["keys"] = list(step.get("keys", ()))
    buttons = list(step.get("mouse_buttons", ()))
    if buttons:
        merged["buttons"] = buttons
    point = step.get("mouse_position")
    if point is not None:
        merged["x"], merged["y"] = int(point[0] * 1280), int(point[1] * 720)
    return merged if merged.get("keys") or merged.get("buttons") else None


def _lifecycle_action(action, viewport):
    keys = list(action.get("keys", ()))
    buttons = list(action.get("buttons", ()))
    result = {"keys": keys, "duration_ms": max(50, int(action.get("duration_ms", 100)))}
    if buttons:
        result["buttons"] = buttons
    point = action.get("mouse_position")
    if point is not None:
        result["x"], result["y"] = int(float(point[0]) * viewport[0]), int(float(point[1]) * viewport[1])
    return result
