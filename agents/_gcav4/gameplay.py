"""V4 observation-to-native-action gameplay loop."""
from __future__ import annotations

import asyncio
import copy
import csv
from collections import deque
from hashlib import blake2b
import io
import json
import math
import shutil
import subprocess
import time
from uuid import uuid4
from pathlib import Path
from typing import Any, Mapping

from PIL import Image, ImageOps

from harnesses.actions import ActionPlan
from harnesses.base import Decision
from agents._gcav4.visuals import ObservationFrame
from agents._gcav4.behaviour import DESCRIPTOR_CONFIDENCE_MIN, _component_id
from agents._gcav4.cpu import ActionCandidate, normalize_scores
from agents._gcav4.start_restart import StartRestart, _classify_lifecycle, _ground_ocr_button_labels_in_visual_rectangles


_STEP3_OPERATION_TIMINGS = (
    "screenshot_decode_ms", "camera_motion_ms", "descriptor_detection_ms",
    "motion_detection_ms", "component_merge_ms", "candidate_association_ms",
    "player_localization_ms", "object_deduplication_ms", "spatial_analysis_ms",
    "behaviour_evaluation_ms",
)


def _record_operation_duration(timings, field, started_at):
    if timings is not None and started_at is not None:
        timings[field] = timings.get(field, 0.0) + (
            time.perf_counter() - started_at) * 1000.0


def _execution_completion_time_s(event, fallback_s: float) -> float:
    """Use the runtime-confirmed terminal frame in the episode clock when available."""
    if isinstance(event, Mapping):
        frame = event.get("terminated_frame")
        frame_duration_ms = event.get("frame_duration_ms")
        if (isinstance(frame, (int, float)) and not isinstance(frame, bool) and
                math.isfinite(float(frame)) and
                isinstance(frame_duration_ms, (int, float)) and
                not isinstance(frame_duration_ms, bool) and
                math.isfinite(float(frame_duration_ms)) and float(frame_duration_ms) > 0):
            completed_at_s = float(frame) * float(frame_duration_ms) / 1000.0
            frame_tolerance_s = float(frame_duration_ms) / 1000.0
            if completed_at_s <= float(fallback_s) + frame_tolerance_s:
                return completed_at_s
    return float(fallback_s)


class GcaV4GameplayMixin:
    """Coordinate current-frame perception, native controls, and async V9 strategy."""

    @staticmethod
    def _confirmed_context_transition(previous_state, lifecycle):
        return (previous_state in {"active", "start", "restart"} and
            lifecycle.state in {"active", "start", "restart", "unknown"} and
            bool(getattr(lifecycle, "transition_confirmed", False)))

    def _initialize_configuration(self, config: Mapping[str, Any]) -> None:
        self._strategic_interval_s = max(1.0, float(config.get("gcav4_strategy_interval_s", 10)))
        backend = str(config.get("gcav4_backend", "gamescaling"))
        timeout_key = "gcav4_codex_timeout_s" if backend == "codex_app_server" else "gcav4_timeout_s"
        timeout_default = 120.0 if backend == "codex_app_server" else config.get(
            "gamescaling_timeout_s", 120.0)
        self._strategic_inference_timeout_s = max(0.1, float(config.get(
            timeout_key, timeout_default)))
        self._strategic_initial_wait_s = max(0.0, float(config.get("gcav4_initial_wait_s", 10)))
        self._strategic_screenshot_frequency_s = max(0.01,
            float(config.get("gcav4_screenshot_frequency_s", 0.6)))
        self._strategic_max_words = max(0, int(config.get("gcav4_max_words", 300)))
        self._strategic_max_images = max(1, int(config.get("gcav4_max_images", 4)))
        self._guidance_weight = max(0.0, float(config.get("gcav4_guidance_weight", 2.4)))
        self._tesseract_executable = shutil.which("tesseract")

    def _reset_episode_state(self) -> None:
        self._objective_indicators: list[dict[str, Any]] = []
        self._gameplay_plan = ""
        self._score_context_generation = 0
        self._context_interruption_latched = False
        self._recovery_active_since_s = None
        self._strategic_recovery_since_s = None
        self._strategic_recovery_evidence = None
        self._last_score = None
        self._last_measurements = None
        self._last_measurement_source_timestamp_s = None
        self._last_arm = None
        self._last_guidance_weight = 0.0
        self._last_observation_id = None
        self._last_observation_time = 0.0
        self._last_native_action = None
        self._action_history = deque()
        self._action_records = {}
        self._pending_lifecycle_evidence = deque(maxlen=128)
        self._strategic_executions = deque(maxlen=32)
        self._strategic_measurement_windows = deque(maxlen=4)
        self._strategic_stagnation = None
        self._strategic_reassessment_pending = None
        self._strategic_progress_at_s = None
        self._verified_failure_lessons = {}
        self._lifecycle_observed_action_ids = set()
        self._processed_measurement_ids = deque(maxlen=128)
        self._processed_measurement_id_set = set()
        self._lifecycle_state = "unknown"
        self._ocr_task = None
        self._ocr_process = None
        self._ocr_source = None
        self._ocr_results: dict[str, dict[str, Any]] = {}
        self._ocr_image = None
        self._ocr_decoded_image = None
        self._ocr_timestamp_s = None
        self._ocr_terminal_sources: set[str] = set()
        self._last_ocr_submitted_at = float("-inf")
        self._metrics = {}
        self._decoded_observation = None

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
        self.explorer.reset_game(info, allowed_keys=keys, allow_mouse=self._allow_mouse,
            episode_id=getattr(context, "episode_id", None))
        self.behaviour.bootstrap_movement_bindings = {
            row["key"]: row["direction"]
            for row in self.explorer.brief.get("movement_bindings", ())
            if row.get("key") in keys and row.get("direction") in
                {"left", "right", "up", "down"}}
        self._start_restart = StartRestart(asynchronous_ocr=True)
        self._ocr_results.clear()
        self._ocr_task = self._ocr_source = None
        self._ocr_terminal_sources.clear()

    @staticmethod
    def _prepare_tesseract_image(image_bytes: bytes, frame=None) -> tuple[int, int, bytes]:
        source = (frame or ObservationFrame.decode(image_bytes)).gray
        width, height = source.size
        prepared = ImageOps.autocontrast(source).point(
            lambda value: 255 if value > 160 else 0)
        buffer = io.BytesIO()
        prepared.save(buffer, format="PNG")
        return width, height, buffer.getvalue()

    @staticmethod
    def _interpret_tesseract_output(stdout: bytes, image_bytes: bytes,
                                    viewport: tuple[int, int], frame=None) -> dict[str, Any]:
        rows = csv.DictReader(io.StringIO(stdout.decode("utf-8", "replace")),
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
        grounded = _ground_ocr_button_labels_in_visual_rectangles(
            boxes, frame.gray if frame is not None else image_bytes)
        recognition = _classify_lifecycle(" ".join(words), grounded, viewport)
        return {"state": recognition.state, "text": recognition.text,
            "button_coordinates_normalized": list(recognition.button) if recognition.button else None,
            "button_regions_normalized": [{"label": label, "bbox": list(box)}
                for label, box in recognition.button_regions_normalized],
            "start_key": recognition.start_key, "restart_key": recognition.restart_key}

    @staticmethod
    def _tesseract(image_bytes: bytes, executable: str) -> dict[str, Any]:
        """Recognize lifecycle text and word boxes from one screenshot."""
        frame = ObservationFrame.decode(image_bytes)
        width, height, ocr_bytes = GcaV4GameplayMixin._prepare_tesseract_image(image_bytes, frame)
        # Sparse-text mode is much faster on game art and still finds HUD and
        # lifecycle overlays. OCR runs off the gameplay thread; allow slower
        # CPU-only machines to finish rather than repeatedly discarding work.
        completed = subprocess.run([executable, "stdin", "stdout", "--psm", "11",
            "-c", "tessedit_create_tsv=1"],
            input=ocr_bytes, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            timeout=8.0, check=False)
        if completed.returncode:
            raise RuntimeError(completed.stderr.decode("utf-8", "replace")[:250])
        return GcaV4GameplayMixin._interpret_tesseract_output(completed.stdout,
            image_bytes, (width, height), frame)

    async def _tesseract_async(self, image_bytes: bytes, executable: str, frame=None) -> dict[str, Any]:
        """Run lifecycle OCR with a cancellable subprocess owned by this episode."""
        width, height, ocr_bytes = await asyncio.to_thread(
            self._prepare_tesseract_image, image_bytes, frame)
        spawn_task = asyncio.create_task(asyncio.create_subprocess_exec(
            executable, "stdin", "stdout", "--psm", "11", "-c", "tessedit_create_tsv=1",
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE))
        try:
            process = await asyncio.shield(spawn_task)
        except asyncio.CancelledError:
            process = await spawn_task
            self._ocr_process = process
            await self._terminate_ocr_process(process)
            raise
        self._ocr_process = process
        try:
            try:
                stdout, stderr = await asyncio.wait_for(process.communicate(ocr_bytes), 8.0)
            except asyncio.TimeoutError:
                await self._terminate_ocr_process(process)
                raise
            if process.returncode:
                raise RuntimeError(stderr.decode("utf-8", "replace")[:250])
        except asyncio.CancelledError:
            await self._terminate_ocr_process(process)
            raise
        finally:
            if self._ocr_process is process:
                self._ocr_process = None
        return await asyncio.to_thread(self._interpret_tesseract_output, stdout,
            image_bytes, (width, height), frame)

    @staticmethod
    async def _terminate_ocr_process(process) -> None:
        if process.returncode is not None:
            return
        try:
            process.terminate()
        except ProcessLookupError:
            pass
        try:
            await asyncio.wait_for(process.wait(), 1.0)
        except asyncio.TimeoutError:
            try:
                process.kill()
            except ProcessLookupError:
                pass
            await process.wait()

    async def _cancel_lifecycle_ocr(self) -> None:
        task = self._ocr_task
        if task is not None:
            if not task.done():
                task.cancel()
            await asyncio.gather(task, return_exceptions=True)
            if self._ocr_task is task:
                self._harvest_lifecycle_ocr()
        process = self._ocr_process
        if process is not None:
            await self._terminate_ocr_process(process)
        self._ocr_task = self._ocr_source = None
        self._ocr_process = None
        self._ocr_image = self._ocr_decoded_image = self._ocr_timestamp_s = None

    def _emit_lifecycle_ocr_terminal(self, source, state: str, **payload) -> None:
        if source is None:
            return
        source = str(source)
        terminal_sources = getattr(self, "_ocr_terminal_sources", None)
        if terminal_sources is None:
            terminal_sources = self._ocr_terminal_sources = set()
        if source in terminal_sources:
            return
        terminal_sources.add(source)
        self._emit_debug_event("gcav4.lifecycle_ocr", {
            "state": state, "source_observation_id": source, **payload})

    def _submit_lifecycle_ocr(self, observation, image: bytes, frame=None) -> None:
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
        self._ocr_decoded_image = frame.rgb if frame is not None else None
        self._ocr_timestamp_s = float(observation.t)
        self._emit_debug_event("gcav4.lifecycle_ocr", {"state": "started",
            "source_observation_id": source_id, "backend": "tesseract"})
        self._ocr_task = asyncio.create_task(self._tesseract_async(
            bytes(image), self._tesseract_executable, frame),
            name="gcav4-tesseract-lifecycle")

    def _emit_decision_stage_timing(self, stage: str, started_at: float,
                                    observation_id: str) -> None:
        if not self.debug_dump_enabled and self._trace_writer is None:
            return
        self._emit_debug_event("gcav4.decision_stage_timing", {
            "stage": stage,
            "duration_ms": round((time.perf_counter() - started_at) * 1000, 3),
            "source_observation_id": observation_id})

    def _harvest_lifecycle_ocr(self) -> None:
        task = self._ocr_task
        if task is None or not task.done():
            return
        source, self._ocr_source = self._ocr_source, None
        source_image, self._ocr_image = self._ocr_image, None
        decoded, self._ocr_decoded_image = self._ocr_decoded_image, None
        source_timestamp_s = getattr(self, "_ocr_timestamp_s", None)
        self._ocr_timestamp_s = None
        self._ocr_task = None
        try:
            result = task.result()
            if self._ocr_results:
                self._ocr_results[next(reversed(self._ocr_results))].pop("source_decoded_image", None)
            self._ocr_results[str(source)] = {"lifecycle": result,
                "source_image_bytes": source_image, "source_decoded_image": decoded,
                "source_observation_id": str(source),
                "source_timestamp_s": source_timestamp_s}
            while len(self._ocr_results) > 8:
                self._ocr_results.pop(next(iter(self._ocr_results)))
            self._emit_lifecycle_ocr_terminal(source, "completed",
                recognized_state=result.get("state"), lifecycle=result)
        except asyncio.CancelledError:
            self._emit_lifecycle_ocr_terminal(source, "cancelled",
                reason="lifecycle OCR task cancelled")
        except Exception as exc:
            self._emit_lifecycle_ocr_terminal(source, "failed",
                error=f"{type(exc).__name__}: {exc}"[:250])

    def _empty_observation_decision(self):
        self.strategy.suspend_publication()
        return self._decision(None, "empty_observation")

    async def _decide_native(self, observation):
        decision_started_at = time.perf_counter()
        timing_enabled = bool(self.debug_dump_enabled or self._trace_writer is not None)
        self._step3_operation_timings = (
            {field: 0.0 for field in _STEP3_OPERATION_TIMINGS} if timing_enabled else None)
        self._step3_pipeline_profile = ({"p02": {}, "p03_calls": [],
            "p04": {}, "p04_color_calls": [], "p04_diagnostic_payload_ms": 0.0,
            "p06_calls": []} if timing_enabled else None)
        self._step3_timing_observation_id = str(
            getattr(observation, "observation_id", "") or "")
        image = observation.image_bytes
        try:
            if image is None and observation.screenshot_path:
                image = observation.screenshot_path.read_bytes()
        except Exception:
            return self._empty_observation_decision()
        image = bytes(image or b"")
        if not image:
            return self._empty_observation_decision()
        if (self.debug_dump_enabled and self.debug_dump_writer is not None and
                not isinstance(getattr(observation, "image_bytes", None),
                    (bytes, bytearray))):
            self._capture_debug_observation(observation, image_bytes=image)
        decode_started_at = (time.perf_counter()
            if self._step3_operation_timings is not None else None)
        try:
            observation_token = (getattr(observation, "observation_id", None),
                float(observation.t))
            cached = self._decoded_observation
            if cached is not None and cached[:2] == (observation_token, image):
                frame = cached[2]
            else:
                frame = ObservationFrame.decode(image)
                self._decoded_observation = (observation_token, image, frame)
            self._viewport = frame.rgb.size
        except Exception:
            _record_operation_duration(self._step3_operation_timings,
                "screenshot_decode_ms", decode_started_at)
            return self._empty_observation_decision()
        _record_operation_duration(self._step3_operation_timings,
            "screenshot_decode_ms", decode_started_at)
        self._game_info["width"], self._game_info["height"] = self._viewport
        self._harvest_lifecycle_ocr()
        self._submit_lifecycle_ocr(observation, image, frame)
        source_id = str(getattr(observation, "observation_id", "") or "")
        ocr = next(reversed(self._ocr_results.values()), None)
        previous = self._last_native_action
        previous_record = (self._action_records.get(previous.get("attempt_id"), {})
            if isinstance(previous, Mapping) else {})
        prior_execution_status = previous_record.get("status")
        physical = _physical_status(observation)
        action_outcome = getattr(observation, "action_outcome", None)
        physical = self._resolve_action_feedback(previous, physical, float(observation.t),
            action_outcome)
        self._resolve_pending_action_feedback(action_outcome, float(observation.t),
            exclude_action_id=(previous.get("attempt_id")
                if isinstance(previous, Mapping) else None))
        stage_started_at = time.perf_counter()
        lifecycle = self._start_restart.observe(image,
            elapsed_s=float(observation.t), observation_id=source_id or None,
            instructions=str(self._game_info.get("controls", "") or "") + " " +
                str(self._game_info.get("description", "") or ""),
            allowed_keys=tuple(self._allowed_keys),
            lifecycle_keys=tuple(self._lifecycle_keys),
            start_keys=tuple(self._start_keys), restart_keys=tuple(self._restart_keys),
            allow_mouse=self._allow_lifecycle_clicks,
            previous_execution_status=physical,
            previous_execution_attempt_id=(previous.get("attempt_id")
                if isinstance(previous, Mapping) else None),
            previous_execution_action=(previous.get("action")
                if isinstance(previous, Mapping) else None),
            previous_execution_dispatched=bool(previous_record.get("dispatch_confirmed")),
            previous_execution_pending=(isinstance(previous, Mapping) and
                self._action_records.get(previous.get("attempt_id"), {}).get("status") == "pending"),
            lifecycle_ocr=ocr.get("lifecycle") if ocr else None,
            lifecycle_ocr_observation_id=ocr.get("source_observation_id") if ocr else None,
            lifecycle_ocr_image_bytes=ocr.get("source_image_bytes") if ocr else None,
            lifecycle_ocr_source_timestamp_s=ocr.get("source_timestamp_s") if ocr else None,
            decoded_image=frame.rgb,
            lifecycle_ocr_decoded_image=ocr.get("source_decoded_image") if ocr else None)
        self._emit_decision_stage_timing("lifecycle_assessment", stage_started_at, source_id)
        lifecycle_debug = {
            "visual_reference_source_observation_id": source_id,
            "visual_reference_matches": [dict(row) for row in
                getattr(self._start_restart, "last_visual_reference_matches", ())],
            "start_reference_match": ({
                "source_observation_id": source_id,
                "reference_observation_id": getattr(self._start_restart,
                    "_reference_start_observation_id", None),
                "similarity": getattr(lifecycle, "start_reference_similarity", None),
                "matches": bool(getattr(lifecycle, "start_reference_similarity", 0) >=
                    getattr(self._start_restart, "similarity_threshold", 1.0))}
                if getattr(lifecycle, "start_reference_similarity", None) is not None
                else None)}
        if (previous_record.get("lifecycle") and physical in {"failed", "unavailable"} and
                physical != prior_execution_status):
            self._emit_debug_event("gca_v4.lifecycle_recovery", {"state": physical,
                "action_id": previous_record["action_id"], "observation_id": source_id,
                **lifecycle_debug})
        if (self._lifecycle_state in {"start", "restart"} and lifecycle.state == "active" and
                getattr(lifecycle, "transition_confirmed", False)):
            self._emit_debug_event("gca_v4.lifecycle_recovery", {"state": "handoff",
                "observation_id": source_id, "from_state": self._lifecycle_state,
                **lifecycle_debug})
        context_transition = self._confirmed_context_transition(
            self._lifecycle_state, lifecycle)
        transition_evidence = []
        transition_cpu_observed = False
        outcome = None
        terminal_gameplay_transition = (
            self._lifecycle_state == "active" and
            lifecycle.state in {"start", "restart"} and
            isinstance(previous, Mapping) and not previous.get("lifecycle") and
            previous.get("attempt_id") and
            previous.get("attempt_id") not in self._lifecycle_observed_action_ids and
            previous_record.get("status") in {"completed", "failed", "unavailable"})
        if terminal_gameplay_transition:
            action_id = str(previous["attempt_id"])
            before_sequence = self.behaviour.evidence_sequence
            terminal_outcome = self.behaviour.observe(image, float(observation.t), decoded_frame=frame,
                previous_step=previous.get("step"), previous_action_id=action_id,
                physical=physical, observation_id=source_id,
                diagnostics=self.debug_dump_enabled, localization_eligible=False,
                operation_timings_ms=self._step3_operation_timings,
                pipeline_profile=self._step3_pipeline_profile)
            self._emit_player_localization_diagnostics(observation, source_id, action_id)
            self._lifecycle_observed_action_ids.add(action_id)
            self._pending_lifecycle_evidence.extend(copy.deepcopy(row)
                for row in self.behaviour.evidence
                if row.get("evidence_sequence", 0) > before_sequence)
            terminal_cpu_observation = type("CpuObservation", (), {"image": image, "decoded_frame": frame,
                "elapsed_s": float(observation.t), "info": {**self._game_info,
                    **(observation.public_info or {})},
                "last_action": getattr(observation, "previous_result", None) or {},
                "observation_id": source_id,
                "episode_id": getattr(observation, "episode_id", None)})()
            self.explorer.observe(terminal_cpu_observation, reward_eligible=False,
                action_had_input=bool(previous.get("action") and
                    previous["action"].get("action") != "wait" and physical == "completed"), execution_id=action_id,
                execution_arm=previous_record.get("learning_identity", previous.get("arm"))
                    if physical == "completed" else None)
            self._credit_behaviour_outcome(terminal_outcome, action_id=action_id)
            self._emit_cpu_reward_debug_events()
            transition_cpu_observed = True
            if terminal_outcome is not None:
                self._emit_debug_event("gca_v4.behaviour", {
                    **self._behaviour_outcome_payload(terminal_outcome,
                        action_id=action_id, source_observation_id=source_id),
                    "before_context_invalidation": True,
                    "lifecycle_terminal_transition": True})
        if (context_transition and not transition_cpu_observed and
                isinstance(previous, Mapping) and
                not previous.get("lifecycle") and previous.get("attempt_id")):
            # Resolve the last gameplay action against the pre-transition
            # guidance before reset_episode_context clears its visual evidence.
            previous_sequence = self.behaviour.evidence_sequence
            transition_outcome = self.behaviour.observe(image, float(observation.t), decoded_frame=frame,
                previous_step=previous.get("step"),
                previous_action_id=previous.get("attempt_id"), physical=physical,
                observation_id=source_id, diagnostics=self.debug_dump_enabled,
                localization_eligible=False,
                operation_timings_ms=self._step3_operation_timings,
                pipeline_profile=self._step3_pipeline_profile)
            self._emit_player_localization_diagnostics(observation, source_id,
                previous.get("attempt_id"))
            transition_evidence = [row for row in self.behaviour.evidence
                if row.get("evidence_sequence", 0) > previous_sequence]
            transition_cpu_observed = True
            cpu_observation = type("CpuObservation", (), {"image": image, "decoded_frame": frame,
                "elapsed_s": float(observation.t), "info": {**self._game_info,
                    **(observation.public_info or {})},
                "last_action": getattr(observation, "previous_result", None) or {},
                "observation_id": source_id,
                "episode_id": getattr(observation, "episode_id", None)})()
            self.explorer.observe(cpu_observation,
                reward_eligible=(lifecycle.state == "active"),
                action_had_input=bool(previous.get("action") and
                    previous["action"].get("action") != "wait" and physical == "completed"),
                execution_id=str(previous["attempt_id"]),
                execution_arm=previous_record.get("learning_identity", previous.get("arm"))
                    if physical == "completed" else None)
            self._credit_behaviour_outcome(transition_outcome,
                action_id=previous["attempt_id"])
            self._emit_cpu_reward_debug_events()
            if transition_outcome is not None:
                self._emit_debug_event("gca_v4.behaviour", {
                    **self._behaviour_outcome_payload(transition_outcome,
                        action_id=str(previous["attempt_id"]),
                        source_observation_id=source_id),
                    "before_context_invalidation": True})
        if context_transition:
            if not getattr(self, "_context_interruption_latched", False):
                self._invalidate_gameplay_context(source_id, float(observation.t))
                if transition_evidence:
                    self.behaviour.evidence.extend(transition_evidence)
                if self._pending_lifecycle_evidence:
                    self.behaviour.evidence.extend(self._pending_lifecycle_evidence)
                    self._pending_lifecycle_evidence.clear()
                self._context_interruption_latched = True
        self._lifecycle_state = lifecycle.state
        # Unknown is not enough to send a first strategy request: an unverified
        # start screen can also have an unknown lifecycle classification. Accept
        # only the controller's confirmed active state or an explicit handoff.
        active = (not lifecycle.owns_input and
            (lifecycle.state == "active" or
                bool(getattr(lifecycle, "transition_confirmed", False))) and
            getattr(lifecycle, "active_evidence_current", True) is not False and
            (getattr(lifecycle, "active_observation_id", None) in {None, source_id}))
        strategic_active = self._stable_strategic_gameplay(
            lifecycle, active, source_id, float(observation.t))
        self._record_strategic_lifecycle(lifecycle, strategic_active, source_id,
            float(observation.t), physical)
        if lifecycle.action is not None:
            self._harvest_strategic_response(observation)
            self._emit_debug_event("gca_v4.lifecycle_recovery", {"state": "selected",
                "action_id": lifecycle.attempt_id, "observation_id": source_id,
                "from_state": lifecycle.state, **lifecycle_debug})
            self._publish_strategic_scheduler_snapshot(observation, active_gameplay=False)
            chosen = _lifecycle_action(lifecycle.action, self._viewport)
            self._register_action(lifecycle.attempt_id, chosen, None, None,
                float(observation.t), lifecycle=True, source_observation_id=source_id)
            self._last_native_action = {"attempt_id": lifecycle.attempt_id,
                "action": chosen, "arm": None, "step": None, "lifecycle": True}
            return self._decision(chosen, "lifecycle_recovery")
        if not active and lifecycle.owns_input:
            self._harvest_strategic_response(observation)
            self._publish_strategic_scheduler_snapshot(observation, active_gameplay=False)
            previous_id = (previous.get("attempt_id")
                if isinstance(previous, Mapping) else None)
            previous_record = self._action_records.get(previous_id)
            if not isinstance(previous_record, Mapping) or previous_record.get("status") != "pending":
                self._last_native_action = None
            return self._decision(None, "lifecycle_wait")

        if strategic_active and self.client is not None:
            if (self.strategy.latest_lifecycle_snapshot or {}).get("recovery"):
                self.strategy.suspend_publication(require_next_sample=True)
            await asyncio.sleep(0)
        cpu_observation = type("CpuObservation", (), {"image": image, "decoded_frame": frame,
            "elapsed_s": float(observation.t), "info": {**self._game_info,
                **(observation.public_info or {})},
            "last_action": getattr(observation, "previous_result", None) or {},
            "observation_id": source_id,
            "episode_id": getattr(observation, "episode_id", None)})()
        if not transition_cpu_observed:
            stage_started_at = time.perf_counter()
            outcome = self.behaviour.observe(image, float(observation.t), decoded_frame=frame,
                previous_step=previous.get("step") if isinstance(previous, Mapping) else None,
                previous_action_id=previous.get("attempt_id") if isinstance(previous, Mapping) else None,
                physical=physical, observation_id=source_id,
                diagnostics=self.debug_dump_enabled, localization_eligible=active,
                operation_timings_ms=self._step3_operation_timings,
                pipeline_profile=self._step3_pipeline_profile,
                action_dispatch_confirmed=bool(previous_record.get("dispatch_confirmed")))
            self._emit_decision_stage_timing("visual_behaviour_observation", stage_started_at, source_id)
            self._emit_player_localization_diagnostics(observation, source_id,
                previous.get("attempt_id") if isinstance(previous, Mapping) else None)
        if not self.debug_dump_enabled and self._trace_writer is not None:
            self._emit_debug_event("gcav4.perception_stage_detail", {
                **getattr(self.behaviour, "last_detection_metrics", {}),
                "source_observation_id": source_id})
        if active:
            self._record_strategic_execution(previous, outcome, source_id)
        request = getattr(self.strategy, "source", None)
        measurement_started = getattr(self.behaviour,
            "strategic_measurement_started", None)
        if (isinstance(request, Mapping) and request.get("request_sent") and
                request.get("request_phase") != "recovery" and callable(measurement_started)):
            measurement_started(request.get("request_id"),
                request.get("source_timestamp_s", float(observation.t)),
                self._strategic_inference_timeout_s)
        # Candidate IDs, descriptors, boxes, and tracks come from this exact
        # frame. Keep the current reward and prior-action evidence in the same
        # snapshot, then apply a completed response before selecting the next action.
        if outcome is not None:
            self._emit_debug_event("gca_v4.behaviour",
                self._behaviour_outcome_payload(outcome,
                    action_id=(str(previous.get("attempt_id"))
                        if isinstance(previous, Mapping) and previous.get("attempt_id") else None),
                    source_observation_id=source_id))
            if outcome.get("input_execution_completed"):
                movement_confirmed = bool(outcome.get("movement_confirmed"))
                self._emit_debug_event("gcastarter.target_navigation", {
                    "state": ("transition_confirmed" if movement_confirmed else
                        "movement_blocked" if outcome.get("blocked") else
                        "movement_unreliable"),
                    "movement_confirmed": movement_confirmed,
                    "movement_status": outcome.get("movement_status"),
                    "action_id": outcome.get("action_id"),
                    "source_observation_id": source_id})
        if not transition_cpu_observed:
            stage_started_at = time.perf_counter()
            self.explorer.observe(cpu_observation, reward_eligible=active,
                action_had_input=bool(previous and previous.get("action") and
                    previous["action"].get("action") != "wait" and physical == "completed"),
                execution_id=(str(previous.get("attempt_id"))
                    if isinstance(previous, Mapping) and previous.get("attempt_id") else None),
                execution_arm=(previous_record.get("learning_identity", previous.get("arm"))
                    if physical == "completed" and isinstance(previous, Mapping) else None))
            self._credit_behaviour_outcome(outcome,
                action_id=(previous.get("attempt_id")
                    if isinstance(previous, Mapping) else None))
            self._emit_cpu_reward_debug_events()
            self._emit_decision_stage_timing("cpu_reward_observation", stage_started_at, source_id)
        prior_requirements = self.behaviour.perception_requirements_key()
        self._harvest_strategic_response(observation)
        perception_changed = prior_requirements != self.behaviour.perception_requirements_key()
        if active and perception_changed:
            stage_started_at = time.perf_counter()
            self.behaviour.observe(image, float(observation.t), decoded_frame=frame,
                previous_step=(previous.get("step")
                    if isinstance(previous, Mapping) else None),
                physical=physical, observation_id=source_id,
                previous_action_id=(previous.get("attempt_id")
                    if isinstance(previous, Mapping) else None),
                diagnostics=self.debug_dump_enabled, relocalization_pass=True,
                operation_timings_ms=self._step3_operation_timings,
                pipeline_profile=self._step3_pipeline_profile,
                action_dispatch_confirmed=bool(previous_record.get("dispatch_confirmed")))
            self._emit_decision_stage_timing("visual_behaviour_relocalization",
                stage_started_at, source_id)
            self._emit_player_localization_diagnostics(observation, source_id,
                previous.get("attempt_id") if isinstance(previous, Mapping) else None)
        self._publish_strategic_scheduler_snapshot(observation, active_gameplay=strategic_active)
        if isinstance(previous, Mapping) and self._action_records.get(
                previous.get("attempt_id"), {}).get("status") == "pending":
            return self._decision(None, "execution_pending")
        if self.behaviour.settling:
            return self._decision(None, "movement_settling")
        else:
            if not self.behaviour.strategy:
                self.explorer.restrict_active_keys(self._gameplay_keys,
                    discrete_movement=self._initial_discrete_movement)
            stage_started_at = time.perf_counter()
            selection = self.behaviour_choice()
            self._emit_decision_stage_timing("cpu_action_selection", stage_started_at, source_id)
            chosen_arm = selection["arm"]
        native = selection["final_action"]
        step = selection["step"]
        kinds = selection["kinds"]
        self._last_arm = chosen_arm
        self.explorer.arm = chosen_arm
        self._last_observation_id = source_id
        if selection.get("targets"):
            navigation = selection.get("navigation", {})
            self._emit_debug_event("gcastarter.target_navigation", {
                "state": "target_available",
                "navigation_mode": navigation.get("mode", "reactive"),
                "target_id": _component_id(selection["targets"][0][2]),
                "source_observation_id": source_id})
        if native:
            action_id = uuid4().hex
            self._register_action(action_id, native, chosen_arm, step, float(observation.t),
                source_observation_id=source_id, targets=selection["targets"],
                stage_id=step.get("stage_id"), action_signature=selection.get("action_signature"),
                learning_identity=selection.get("learning_identity"))
            named_action_names = tuple(row["name"] for row in
                (self.behaviour.strategy or {}).get("controls", {}).get("actions", ())
                if ((row.get("key") is not None and
                        row.get("key") in native.get("keys", ())) or
                    (row.get("mouse_button") is not None and
                        row.get("mouse_button") in native.get("buttons", ()))))
            if named_action_names:
                self._action_records[action_id]["named_action_names"] = named_action_names
                self._action_records[action_id]["named_action_target_ids"] = [
                    _component_id(row[2]) for row in selection.get("targets", ())]
            self._last_native_action = {"attempt_id": action_id, "step": step,
                "action": native, "arm": chosen_arm, "lifecycle": False}
            self.behaviour.dispatched(step, kinds, action_id=action_id,
                targets=selection["targets"], named_action_names=named_action_names)
            stage = self.behaviour.behaviour_sequence_index
            if stage < len(self.behaviour.behaviour_sequence_state):
                stage_state = self.behaviour.behaviour_sequence_state[stage]
                if stage_state.get("last_action_id") == action_id:
                    record = self._action_records[action_id]
                    record["stage_id"] = stage_state["id"]
                    stage_definition = self.behaviour.strategy["behaviour_sequence"][stage]
                    record["start_conditions"] = copy.deepcopy(stage_definition.get("start_conditions", ()))
            movement_selected = bool(self.behaviour.movement_keys(step))
            if selection.get("targets") and movement_selected:
                navigation = selection.get("navigation", {})
                self._emit_debug_event("gcastarter.target_navigation", {
                    "state": "move", "movement_selected": True,
                    "navigation_mode": navigation.get("mode", "reactive"),
                    "navigation_route_cells": len(navigation.get("route", ())),
                    "planned_control_keys": list(navigation.get("keys") or ()),
                    "selected_control_keys": list(self.behaviour.movement_keys(step)),
                    "target_id": _component_id(selection["targets"][0][2]),
                    "action_id": action_id, "source_observation_id": source_id})
        else:
            self._last_native_action = None
        self._emit_debug_event("gcav4.action_selection", {
            "mechanism": ("reactive" if getattr(self, "_architecture_variant", None) == "E03"
                else "ucb_plus_behaviour" if self.behaviour.strategy else "ucb"),
            "stage_id": (selection["learning_identity"][1][0]
                if selection.get("learning_identity") else None),
            "stage_state": self.behaviour._advance_behaviour_sequence(),
            "arm": self._arm_record(chosen_arm),
            "player_located": self.behaviour.player is not None,
            "navigation": {key: value for key, value in
                selection.get("navigation", {}).items() if key != "target"},
            "localization_source": self.behaviour.localization_source,
            "target_count": sum(len(row[2]) for row in self.behaviour.visible),
            "active_control_keys": sorted(self.explorer.brief.get("keys", ())),
            "discrete_movement": bool(self.explorer._discrete_movement),
            "candidate_arm_count": len(self.explorer.arms),
            "behaviours": list(kinds), "action": native,
            "action_signature": selection.get("action_signature"),
            "learning_identity": selection.get("learning_identity"),
            "action_id": (action_id if native else None),
            **selection.get("score_diagnostics", {}),
            "observation_id": source_id})
        targets = self.behaviour.targets()
        self._emit_debug_event("gca_v4.behaviour", {"state": "guided" if kinds else "exploring",
            "player_located": self.behaviour.player is not None,
            "localization_eligible": bool(active),
            "localization_source": self.behaviour.localization_source,
            "visual_localization_attempted": bool(active and
                (self.behaviour.strategy or {}).get("player", {}).get("mode") == "visual"),
            "player_position_current": self.behaviour._current_localization(self.behaviour.player),
            "localization_rejection": self.behaviour.localization_rejection,
            "target_located": bool(targets),
            "targets": [{"kind": kind, "id": _component_id(obj), "point": obj.point,
                         "priority": priority}
                        for kind, _, obj, priority in targets],
            "guided_behaviours": list(kinds),
            "guidance_weight": getattr(self, "_last_guidance_weight", 0.0),
            "source_observation_id": source_id})
        self._emit_decision_stage_timing("decision_total", decision_started_at, source_id)
        return self._decision(native, "behaviour_guidance" if kinds else "ucb_exploration")

    def _register_action(self, action_id, action, arm, step, started_at_s, *,
                         lifecycle=False, source_observation_id=None, targets=(),
                         stage_id=None, action_signature=None, learning_identity=None):
        if not action_id:
            return None
        key = str(action_id)
        history_matches = [record for record in self._action_history
            if str(record.get("action_id")) == key]
        record = history_matches[0] if history_matches else self._action_records.get(key)
        if record is not None:
            self._action_records[key] = record
            if len(history_matches) != 1 or not history_matches:
                self._action_history = deque([item for item in self._action_history
                    if str(item.get("action_id")) != key])
                self._action_history.append(record)
            self._evict_action_records()
            return record
        signature = action_signature or _action_signature(_canonical_actions(action))
        identity = (learning_identity or _learning_identity(signature, stage_id, targets)
            if not lifecycle and arm is not None else None)
        record = {"action_id": key, "execution_id": key, "action": dict(action or {}),
            "proposed_arm": arm, "action_signature": signature, "learning_identity": identity,
            "target_ids": tuple(dict.fromkeys(_component_id(row[2]) for row in targets)),
            "stage_id": stage_id,
            "score_generation": self._score_context_generation,
            "policy": (self.behaviour.strategy or {}).get("gameplay_policy", ""),
            "policy_id": (self.behaviour.strategy or {}).get("policy_id"),
            "tactic_id": (self.behaviour.strategy or {}).get("tactic_id"),
            "arm": arm, "step": step, "started_at_s": float(started_at_s),
            "source_observation_id": source_observation_id,
            "duration_ms": float((action or {}).get("duration_ms", 200)),
            "measurement_processed": False,
            "execution_evidence_received": False,
            "status": "pending", "completed_at_s": None, "lifecycle": lifecycle}
        if not lifecycle and step is not None:
            action = record["action"]
            selected = getattr(self.behaviour, "selected_target", None)
            primary = next((row for row in targets if selected and
                (row[0], row[2].semantic_class_id or row[1], _component_id(row[2])) == selected),
                targets[0] if targets else None)
            target = primary[2] if primary else None
            pointer = (action.get("x"), action.get("y"))
            clicked = [row[2] for row in targets if action.get("buttons") and
                all(isinstance(value, (int, float)) for value in pointer) and
                math.dist(pointer, row[2].point) <= 2]
            record["interaction_target_id"] = _component_id(clicked[0]) if len(clicked) == 1 else None
            record["feedback_target"] = ((_component_id(target), target.semantic_class_id,
                primary[0]) if target is not None else (None, None, None))
            record["feedback_origin"] = self._strategic_geometry(source_observation_id, target)
            record["feedback_generation"] = self._score_context_generation
        self._action_history.append(record)
        self._action_records[key] = record
        self._evict_action_records()
        self._emit_debug_event("gca_v4.action_proposed", {
            "state": "selected", "action_id": key,
            "action": dict(record.get("action") or {}),
            "source_observation_id": source_observation_id,
            "lifecycle": bool(lifecycle)})
        return record

    def _strategic_geometry(self, observation_id, target):
        player = self.behaviour.player
        player_point = (list(player.point) if player is not None and
            player.confidence >= DESCRIPTOR_CONFIDENCE_MIN else None)
        target_point = (list(target.point) if target is not None and
            target.confidence >= DESCRIPTOR_CONFIDENCE_MIN else None)
        return {"observation_id": observation_id, "viewport": list(self.behaviour.viewport),
            "player_px": player_point, "target_px": target_point,
            "distance_px": round(math.dist(player_point, target_point), 2)
            if player_point is not None and target_point is not None else None}

    def _record_strategic_execution(self, previous, outcome, observation_id):
        if not isinstance(previous, Mapping):
            return None
        record = self._action_records.get(previous.get("attempt_id"))
        if not record or record.get("feedback_generation") != self._score_context_generation:
            return None
        status = record["status"]
        if status == "pending" or (record.get("feedback_recorded") and not outcome):
            return None
        outcome = outcome or {}
        target_id, class_id, behaviour = record["feedback_target"]
        target = next((obj for kind, _, objects, _ in self.behaviour.visible
            for obj in objects if target_id is not None and kind == behaviour
            and _component_id(obj) == target_id and obj.semantic_class_id == class_id), None)
        before = record["feedback_origin"]
        after = self._strategic_geometry(observation_id, target)
        comparable = (before["viewport"] == after["viewport"] and
            outcome.get("movement_status") != "unreliable_localization" and
            bool(outcome) and observation_id != before["observation_id"])
        child = next((row for row in outcome.get("outcomes", ()) if target_id is not None and
            row.get("target_id") == target_id and row.get("behaviour", behaviour) == behaviour
            and row.get("class_id", class_id) == class_id), {})
        if status == "completed" and not record.get("dispatch_confirmed"):
            status = "unavailable"
        execution = record.get("execution_event") or {}
        reason = (execution.get("error") or execution.get("reason")) if status != "completed" else None
        if status == "unavailable" and not reason:
            reason = "matching_execution_evidence_unavailable"
        navigation = child.get("outcome")
        if not reason and navigation in {"blocked_movement", "movement_away", "no_progress", "target_lost"}:
            reason = navigation
        if not reason and outcome.get("movement_status") == "unreliable_localization":
            reason = "unreliable_localization"
        displacement = ([round(end - start, 2)
            for start, end in zip(before["player_px"], after["player_px"])]
            if comparable and before["player_px"] and after["player_px"] else None)
        direction = (None if displacement is None else
            [negative if delta < 0 else positive
                for delta, negative, positive in zip(displacement, ("left", "up"), ("right", "down"))
                if delta != 0])
        reported_action = record.get("accepted_action") or record["action"]
        signature = record.get("actual_action_signature")
        if signature and status == "completed":
            reported_action = {"action": signature[0], "keys": list(signature[1]),
                "buttons": list(signature[2])}
        report = {"action_id": record["action_id"], "stage_id": record.get("stage_id"),
            "observed_at_s": self._last_observation_time,
            "policy_id": record.get("policy_id"), "tactic_id": record.get("tactic_id"),
            "target_id": target_id, "class_id": class_id,
            "interaction_target_id": record.get("interaction_target_id"),
            "behaviour": behaviour, "action": reported_action, "input_status": status,
            "actual_action_signature": signature,
            "dispatch_confirmed": bool(record.get("dispatch_confirmed")),
            "dispatch_source_observation_id": record.get("dispatch_source_observation_id"),
            "navigation_outcome": navigation, "movement_status": outcome.get("movement_status"),
            "objective_achieved": True if child.get("achievement_confirmed") else None,
            "failure_reason": str(reason)[:180] if reason else None,
            "before": before, "after": after, "distance_basis": "center_to_center",
            "distance_change_px": round(after["distance_px"] - before["distance_px"], 2)
                if comparable and None not in (before["distance_px"], after["distance_px"]) else None,
            "player_displacement_px": displacement, "movement_direction": direction}
        record["feedback_recorded"] = True
        self._strategic_executions = deque((row for row in self._strategic_executions
            if row["action_id"] != report["action_id"]), maxlen=self._strategic_executions.maxlen)
        self._strategic_executions.append(report)
        self._emit_debug_event("gcav4.strategic_execution_feedback", report)
        self._assess_strategic_execution(report)
        return report

    def _clear_strategic_stagnation(self):
        self._strategic_stagnation = None
        self._strategic_reassessment_pending = None
        self._strategic_measurement_windows.clear()

    @staticmethod
    def _execution_objective(report):
        return (report.get("tactic_id") or report.get("policy_id"),
            *(report.get(key) for key in ("stage_id", "behaviour", "class_id", "target_id")))

    def _request_strategic_reassessment(self, report):
        self._retain_strategic_failure(report)
        previous = self._strategic_stagnation
        if (previous and previous["objective"] == report["objective"] and
                previous["reason"] == report["reason"]):
            self._strategic_stagnation = {**report, "evidence_id": previous["evidence_id"]}
            return
        self._strategic_stagnation = {**report,
            "evidence_id": str(report["attempted_actions"][0]["action_id"])}
        self._strategic_reassessment_pending = self._strategic_stagnation["evidence_id"]
        self._emit_debug_event("gcav4.strategic_stagnation", {
            "state": "reassessment_requested", **self._strategic_stagnation})

    def _retain_strategic_failure(self, report):
        from .episode_memory import apply_memory_updates_compacted

        _, stage, behaviour, class_id, _ = report["objective"]
        reason = report["reason"]
        key = f"{stage}:{behaviour}:{class_id}:{reason}"
        entry_id = "failure-" + blake2b(key.encode(), digest_size=8).hexdigest()
        attempts = report["attempted_actions"]
        actions = sorted({str(value) for row in attempts
            for field in ("keys", "buttons") for value in row["action"].get(field, ())})
        context = " ".join(str(part) for part in (stage, behaviour, class_id) if part)[:100]
        tactic = ", ".join(actions[:8])[:80] or "native input"
        if report.get("failure_unit") == "measurement_windows":
            consequences = report["consequences"]
            visible = "; ".join(consequences.get("visible_failures", ()))[:140]
            indicator = consequences.get("unchanged_indicator")
            observation = visible or f"measured {indicator or 'objective'} stayed unchanged"
            if consequences.get("scope") == "ambiguous_policy_interval":
                context = "an interval with uncertain tactic attribution"
            lesson = (f"During {context or 'the current policy'}, {tactic} coincided with "
                f"{observation} across {report['failure_count']} measurement windows.")
        else:
            outcomes = sorted({row.get("outcome") or "input failure" for row in attempts})
            observation = ", ".join(outcome.replace("_", " ") for outcome in outcomes)
            lesson = (f"For {context or 'the current objective'}, {tactic} produced "
                f"{observation} over {report['failure_count']} attempts.")
        common = {"category": "FAILURES", "content": lesson}
        update = ({"op": "UPDATE", "entry_id": entry_id, **common}
            if any(row["id"] == entry_id for row in self._episode_memory)
            else {"op": "ADD", "id": entry_id, **common})
        try:
            self._episode_memory, _ = apply_memory_updates_compacted(
                self._episode_memory, [update], strategic_objective=self._gameplay_plan,
                evidence_entry_ids={entry_id, *self._verified_failure_lessons})
        except (TypeError, ValueError, KeyError) as error:
            self._emit_debug_event("gcav4.strategic_failure_memory", {
                "state": "failed", "entry_id": entry_id, "error": str(error)[:180]})
            return
        verified_ids = {row["action_id"] for row in attempts
            if row.get("input_status") == "completed" and row.get("outcome") in
            {"movement_away", "blocked_movement", "no_progress"}}
        if len(verified_ids) >= 2:
            self._verified_failure_lessons[entry_id] = lesson
        retained = {row["id"]: row["content"] for row in self._episode_memory}
        self._verified_failure_lessons = {key: value for key, value in
            self._verified_failure_lessons.items() if retained.get(key) == value}
        self._emit_debug_event("gcav4.strategic_failure_memory", {
            "state": "retained" if entry_id in retained else "omitted",
            "entry_id": entry_id, "operation": update["op"], "verified_actions": len(verified_ids),
            "source_observation_id": report["source_observation_id"]})

    def _assess_strategic_execution(self, report):
        if report["input_status"] not in {"completed", "failed"}:
            return
        objective = self._execution_objective(report)
        if not any(objective[1:]):
            return
        progress = {"distance_improved", "reached", "collection_confirmed", "interaction_completed"}
        if report["objective_achieved"] is True or (
                report["input_status"] == "completed" and report["navigation_outcome"] in progress):
            if (self._strategic_stagnation and self._strategic_stagnation["objective"] == objective
                    and self._strategic_stagnation["reason"] != "sustained_no_objective_progress"):
                self._clear_strategic_stagnation()
            return
        failures = {"blocked_movement", "movement_away", "no_progress"}
        attempts = {}
        for row in reversed(self._strategic_executions):
            if (self._strategic_progress_at_s is not None and
                    row.get("observed_at_s", 0) <= self._strategic_progress_at_s):
                break
            if self._execution_objective(row) != objective:
                continue
            if row["objective_achieved"] is True or row["navigation_outcome"] in progress:
                break
            if (row["input_status"] == "failed" or row["objective_achieved"] is False or
                    row["input_status"] == "completed" and row["navigation_outcome"] in failures):
                attempts.setdefault(row["action_id"], row)
        away = sum(row["navigation_outcome"] == "movement_away" for row in attempts.values())
        if len(attempts) >= 2:
            self._request_strategic_reassessment({
                "objective": objective, "stage_id": report["stage_id"],
                "reason": "repeated_movement_away" if away >= 2 else "repeated_unsuccessful_actions",
                "failure_count": len(attempts),
                "attempted_actions": [{"action_id": row["action_id"], "action": row["action"],
                    "input_status": row["input_status"], "outcome": row["navigation_outcome"],
                    "distance_change_px": row["distance_change_px"]}
                    for row in list(attempts.values())[:4]],
                "source_observation_id": report["after"]["observation_id"]})

    def _assess_strategic_measurement(self, measurements, target_feedback, policy_id):
        if not policy_id:
            return
        score_delta = measurements.get("score_delta")
        scoped = measurements.get("policy_feedback", {})
        policies = {row["id"] for row in scoped.get("policies", ())}
        same_policy = policies == {policy_id}
        if policy_id not in policies:
            return
        strategy = self.behaviour.strategy or {}
        goals = {condition.get("indicator") for stage in strategy.get("behaviour_sequence", ())
            for condition in stage.get("success_conditions", ())
            if condition.get("kind") == "objective_progress"}
        indicators = {}
        for name, row in measurements.get("indicator_evidence", {}).items():
            semantics = row.get("reward_semantics") or {}
            interval_ids = measurements.get("attributed_action_ids_by_indicator", {}).get(name) or ()
            if (name not in goals or semantics.get("direction") not in {"increase", "decrease"}
                    or not interval_ids):
                continue
            progress = self.explorer._objective_progress(
                row.get("previous_value"), row.get("current_value"), semantics)
            if progress is not None:
                indicators[name] = (progress, row.get("measurement_interval"), interval_ids)
        if (same_policy and (score_delta is not None and score_delta > 0 or
                any(item[0] > 0 for item in indicators.values())) or
                any(row.get("achievement_confirmed") and
                    (self._action_records.get(row.get("action_id")) or {}).get("policy_id") == policy_id
                    for row in target_feedback)):
            observed_at = measurements.get("measurement_source_timestamp_s")
            if isinstance(observed_at, (int, float)):
                self._strategic_progress_at_s = max(
                    self._strategic_progress_at_s or float("-inf"), observed_at)
            self._clear_strategic_stagnation()
            return
        metric = ("score", measurements.get("measurement_interval_s"),
            measurements.get("attributed_action_ids", ())) if score_delta == 0 else next((
                (name, interval, ids) for name, (progress, interval, ids) in sorted(indicators.items())
                if progress == 0 and interval), (None, None, ()))
        indicator_name, interval, metric_actions = metric
        action_ids = (*metric_actions, *measurements.get("failure_action_ids", ()))
        actions = [self._action_records.get(action_id) for action_id in dict.fromkeys(action_ids)]
        actions = [row for row in actions if row and row.get("policy_id") == policy_id
            and row.get("status") == "completed" and row.get("dispatch_confirmed")
            and row.get("action", {}).get("action") != "wait"]
        source_id = measurements.get("source_observation_id")
        visible_failures = set(measurements.get("gameplay_failures", ()))
        if not source_id or not (actions or visible_failures) or any(row["source"] == source_id
                for row in self._strategic_measurement_windows):
            return
        start, end = interval or (None, None)
        window = {"source": source_id, "policy_id": policy_id, "visible_failures": visible_failures,
            "interval": (start, end), "indicator": indicator_name,
            "has_zero_delta": indicator_name is not None and same_policy and any(
                row["action_id"] in metric_actions for row in actions),
            "ambiguous_policy": not same_policy,
            "actions": [{"action_id": row["action_id"],
                "action": row.get("accepted_action") or row["action"],
                "stage_id": row.get("stage_id")} for row in actions]}
        previous = self._strategic_measurement_windows[-1] if self._strategic_measurement_windows else None
        self._strategic_measurement_windows.append(window)
        if previous is None or previous["policy_id"] != policy_id:
            return
        repeated = sorted(previous["visible_failures"] & visible_failures)
        first, boundary = previous["interval"]
        sustained = (window["has_zero_delta"] and previous["has_zero_delta"]
            and previous["indicator"] == indicator_name
            and None not in (first, boundary, start, end) and boundary == start and
            end - first >= self._strategic_interval_s * 2 - 1e-9)
        if not (repeated or sustained):
            return
        attempts = list({row["action_id"]: row for row in previous["actions"] + window["actions"]}.values())
        if not attempts:
            return
        stage_ids = {row["stage_id"] for row in attempts}
        stage_id = next(iter(stage_ids)) if len(stage_ids) == 1 else None
        self._request_strategic_reassessment({
            "objective": (policy_id, stage_id, None, None, None), "stage_id": stage_id,
            "reason": "repeated_visible_failure" if repeated else "sustained_no_objective_progress",
            "failure_count": 2, "failure_unit": "measurement_windows",
            "attempted_actions": attempts[-4:], "source_observation_id": source_id,
            "consequences": {"score_change": score_delta, "visible_failures": repeated[:2],
                "unchanged_indicator": indicator_name if sustained else None,
                "source_observations": [previous["source"], source_id],
                "scope": ("ambiguous_policy_interval" if any(
                    entry["ambiguous_policy"] or not entry["actions"] for entry in (previous, window))
                    else "policy_interval")}})

    def _resolve_action_feedback(self, previous, physical, now_s, action_outcome=None):
        if not isinstance(previous, Mapping):
            return "unavailable"
        action_id = previous.get("attempt_id")
        record = self._action_records.get(action_id)
        if record is None:
            return physical
        self._emit_named_action_dispatch(record, action_outcome)
        expected_id = record.get("action_id")
        dispatches = [event for event in (getattr(action_outcome, "input_events", ()) or ())
            if isinstance(event, Mapping) and str(event.get("gca_action_id") or "") ==
                str(expected_id) and event.get("pre_action_observation_id",
                    event.get("source_observation_id")) not in (None, "") and
                (not record.get("lifecycle") or event.get("pre_action_observation_id",
                    event.get("source_observation_id")) == record.get("source_observation_id")) and
                (event.get("physical_dispatch_id") or event.get("event_id"))]
        dispatch_sources = list(dict.fromkeys(str(event.get("pre_action_observation_id",
            event.get("source_observation_id"))) for event in dispatches))
        if dispatch_sources:
            record["dispatch_source_observation_id"] = dispatch_sources[0]
        if record["status"] in {"completed", "failed", "not_dispatched"}:
            self._emit_named_action_feedback(record)
            execution_event = record.get("execution_event") or {}
            if (record.get("lifecycle") and
                    str(execution_event.get("state") or "").casefold() == "cancelled" and
                    execution_event.get("actual_input") is False):
                return "not_dispatched"
            return record["status"]
        outcome = action_outcome
        execution_events = getattr(outcome, "execution_events", ()) or ()
        expected_id = record.get("action_id")
        source_id = record.get("dispatch_source_observation_id") or record.get(
            "source_observation_id")
        matching_events = []
        for event in execution_events:
            if not isinstance(event, Mapping):
                continue
            event_action_id = event.get("gca_action_id")
            event_source_id = event.get("pre_action_observation_id",
                event.get("source_observation_id"))
            same_action = (expected_id is not None and event_action_id not in (None, "")
                and str(event_action_id) == str(expected_id))
            source_matches = (not source_id or event_source_id in (None, "") or
                event_source_id == source_id)
            # A terminal event with actual_input confirms the source at which the
            # adapter really dispatched this action. It can differ from the older
            # observation that produced the CPU proposal after delayed decisions.
            if same_action and (source_matches or (not record.get("lifecycle") and
                    event.get("actual_input") is True)):
                if event_source_id not in (None, "") and event.get("actual_input") is True:
                    record["dispatch_source_observation_id"] = str(event_source_id)
                matching_events.append(event)
        # Older adapter events can omit the policy ID while retaining the
        # observation that produced the dispatched action.
        if not matching_events and source_id and len(execution_events) == 1:
            event = execution_events[0]
            if (isinstance(event, Mapping) and event.get("gca_action_id") in (None, "") and
                    event.get("pre_action_observation_id",
                        event.get("source_observation_id")) == source_id):
                matching_events.append(event)
        terminal_states = {"completed", "complete", "failed", "cancelled",
            "interrupted", "partial", "mismatch", "horizon_exhausted"}
        terminal_events = [event for event in matching_events
            if str(event.get("state") or "").casefold() in terminal_states]
        matched_event = terminal_events[-1] if terminal_events else (
            matching_events[-1] if matching_events else None)
        event_state = str(matched_event.get("state") or "").casefold() if matched_event else ""
        if (event_state in {"cancelled", "canceled"} and matched_event.get("actual_input") is False):
            record["status"] = "not_dispatched"
            record["execution_event"] = dict(matched_event)
            record["runtime_execution_id"] = matched_event.get("execution_id")
            record["execution_evidence_received"] = True
            record["accepted_action"] = dict(record.get("action") or {})
            self._evict_action_records()
            return "not_dispatched"
        execution_status = ("completed" if event_state in {"completed", "complete"} else
            "failed" if event_state in {"failed", "cancelled", "interrupted", "partial",
                "mismatch", "horizon_exhausted"} else "pending")
        # The adapter returns one ActionOutcome for the immediately preceding
        # execution. A missing event is valid for rejected non-program input;
        # in that case its aggregate program_status still belongs to this
        # action. Never use that aggregate across an explicit, mismatched ID.
        aggregate_status = str(getattr(outcome, "program_status", "") or "").casefold()
        if (execution_status == "pending" and not execution_events and
                aggregate_status in {"success", "complete", "completed"}):
            execution_status = "completed"
        elif (execution_status == "pending" and not execution_events and
                aggregate_status in {"failed", "error", "cancelled", "interrupted"}):
            execution_status = "failed"
        signature = record.get("action_signature")
        wait_confirmed = (execution_status == "completed" and signature and
            signature[0] == "wait")
        if (dispatches or wait_confirmed or (matched_event and
                matched_event.get("actual_input") is True)):
            record["dispatch_confirmed"] = True
            dispatch_times = [float(row["input_dispatch_game_time_s"]) for row in dispatches
                if isinstance(row.get("input_dispatch_game_time_s"), (int, float)) and
                    math.isfinite(float(row["input_dispatch_game_time_s"])) and
                    float(row["input_dispatch_game_time_s"]) <= now_s]
            if dispatch_times:
                record["started_at_s"] = min(dispatch_times)
            identity = record.get("learning_identity")
            dispatched_actions = []
            for event in dispatches:
                native = event.get("action")
                if isinstance(native, Mapping) and native not in dispatched_actions:
                    dispatched_actions.append(native)
            accepted = dispatched_actions or getattr(outcome, "actions", ())
            actual = _action_signature(accepted) if accepted else (
                signature if wait_confirmed else None)
            if actual is None:
                actual = _wrapped_action_signature(accepted, signature)
            if actual is None and dispatches and getattr(outcome, "actions", ()):
                accepted_signature = _action_signature(outcome.actions)
                if accepted_signature is not None and _dispatch_matches(
                        dispatches, accepted_signature):
                    actual = accepted_signature
            if actual is not None:
                record["actual_action_signature"] = actual
            if identity and not record.get("learning_checked") and (
                    not signature or signature[0] != "click" or len(signature[2]) <= 1 or
                    execution_status in {"completed", "failed"}):
                record["learning_checked"] = True
                record["actual_action_signature"] = actual
                if actual is None:
                    record["learning_identity"] = None
                elif actual != signature:
                    record["learning_identity"] = (
                        (*actual[:3], identity[0][3], *actual[4:])
                        if signature and actual[3] == signature[3] else actual, identity[1])
                    if signature and actual[3] != signature[3]:
                        record["target_ids"] = ()
                    # A different native input invalidates pending movement interpretation.
                    pending = self.behaviour.pending
                    if pending is not None and pending.action_id == record["action_id"]:
                        self.behaviour.pending = None
                self.explorer.record_execution_attempt(record["execution_id"],
                    record["learning_identity"], execution=record)
        if execution_status in {"completed", "failed"}:
            record["status"] = execution_status
            record["execution_event"] = (dict(matched_event) if matched_event else {
                "gca_action_id": expected_id, "state": execution_status,
                "source": "aggregate_program_status"})
            record["runtime_execution_id"] = matched_event.get("execution_id") if matched_event else None
            record["execution_evidence_received"] = True
            record["accepted_action"] = dict(record.get("action") or {})
            if execution_status == "completed":
                completed_at_s = _execution_completion_time_s(matched_event, now_s)
                record["completed_at_s"] = completed_at_s
                if record.get("learning_identity") is not None and record.get("dispatch_confirmed"):
                    self.explorer.mark_execution_terminal(record["execution_id"],
                        record["learning_identity"], completed_at_s=completed_at_s)
            else:
                record["measurement_processed"] = True
            self._evict_action_records()
            self._emit_named_action_feedback(record)
            if (record.get("lifecycle") and event_state == "cancelled" and
                    matched_event.get("actual_input") is False):
                return "not_dispatched"
            return execution_status
        if record["status"] in {"completed", "failed", "unavailable"}:
            return record["status"]
        deadline = record["started_at_s"] + max(.5, record["duration_ms"] / 1000) + 1.0
        if float(now_s) >= deadline:
            record["status"] = "unavailable"
            record["resolved_at_s"] = float(now_s)
            self._evict_action_records()
            self._emit_named_action_feedback(record)
            return "unavailable"
        record["status"] = "pending"
        return "pending"

    def _resolve_pending_action_feedback(self, action_outcome, now_s, *,
                                         exclude_action_id=None):
        """Reconcile late terminal events with retained actions by ID and provenance.

        A no-op or a delayed strategic decision can replace ``_last_native_action``
        before an asynchronous completion arrives. The execution event still carries
        the dispatched action ID and source observation, so it can safely finalize
        that pending record without depending on the most recent action pointer.
        """
        events = getattr(action_outcome, "execution_events", ()) or ()
        terminal_states = {"completed", "complete", "failed", "cancelled",
            "interrupted", "partial", "mismatch", "horizon_exhausted"}
        terminal_ids = set()
        for event in events:
            if not isinstance(event, Mapping):
                continue
            action_id = event.get("gca_action_id")
            state = str(event.get("state") or "").casefold()
            if action_id not in (None, "") and state in terminal_states:
                terminal_ids.add(str(action_id))
        if not terminal_ids:
            return
        for record in tuple(self._action_history):
            action_id = str(record.get("action_id") or "")
            if (not action_id or action_id == str(exclude_action_id or "") or
                    action_id not in terminal_ids or record.get("status") != "pending"):
                continue
            source_id = record.get("dispatch_source_observation_id") or record.get(
                "source_observation_id")
            if source_id and not any(isinstance(event, Mapping) and
                    str(event.get("gca_action_id") or "") == action_id and
                    str(event.get("state") or "").casefold() in terminal_states and
                    event.get("pre_action_observation_id",
                        event.get("source_observation_id")) in (None, "", source_id)
                    for event in events):
                continue
            self._resolve_action_feedback({"attempt_id": action_id}, "pending",
                now_s, action_outcome)

    def _emit_named_action_dispatch(self, record, action_outcome):
        names = record.get("named_action_names", ())
        if not names or record.get("named_action_dispatch_emitted"):
            return
        events = getattr(action_outcome, "input_events", ()) or ()
        action_id = record.get("action_id")
        source_id = record.get("source_observation_id")
        matched = []
        for event in events:
            if not isinstance(event, Mapping):
                continue
            event_id = event.get("gca_action_id")
            event_source = event.get("pre_action_observation_id",
                event.get("source_observation_id"))
            if (event_id not in (None, "") and str(event_id) == str(action_id) and
                    (not source_id or event_source in (None, "") or
                        event_source == source_id)):
                matched.append(event)
        if not matched and len(events) == 1 and source_id:
            event = events[0]
            if (isinstance(event, Mapping) and event.get("gca_action_id") in (None, "") and
                    event.get("pre_action_observation_id",
                        event.get("source_observation_id")) == source_id):
                matched.append(event)
        if not matched:
            return
        record["named_action_dispatch_emitted"] = True
        self._emit_debug_event("gca_v4.named_action_dispatched", {
            "state": "dispatched", "action_id": action_id,
            "names": list(names),
            "target_ids": list(record.get("named_action_target_ids", ())),
            "source_observation_id": source_id,
            "physical_dispatch_ids": [row.get("physical_dispatch_id")
                for row in matched if row.get("physical_dispatch_id")]})

    def _evict_action_records(self):
        """Prefer fully processed records, then prune the oldest terminal evidence."""
        limit = 512
        while len(self._action_records) > limit or len(self._action_history) > limit:
            victim = next((record for record in self._action_history
                    if ((record.get("status") in {"failed", "unavailable", "not_dispatched"} and
                        record.get("execution_evidence_received")) or
                    (record.get("status") == "completed" and
                        (record.get("arm") is None or record.get("measurement_processed"))))),
                None)
            if victim is None:
                victim = next((record for record in self._action_history
                    if record.get("status") in {"completed", "failed", "unavailable"}),
                    None)
            if victim is None:
                break
            self._action_history.remove(victim)
            if self._action_records.get(str(victim.get("action_id"))) is victim:
                self._action_records.pop(str(victim["action_id"]), None)

    def _emit_named_action_feedback(self, record):
        names = record.get("named_action_names", ())
        if (not names or not record.get("named_action_dispatch_emitted") or
                record.get("named_action_feedback_emitted")):
            return
        if record.get("status") not in {"completed", "failed", "unavailable"}:
            return
        record["named_action_feedback_emitted"] = True
        self._emit_debug_event("gca_v4.named_action_execution", {
            "state": record["status"], "action_id": record.get("action_id"),
            "names": list(names), "completed_at_s": record.get("completed_at_s"),
            "source_observation_id": record.get("source_observation_id")})

    def _record_strategic_lifecycle(self, lifecycle, stable, observation_id, timestamp_s, physical):
        if stable:
            self._strategic_recovery_since_s = None
        elif (self._strategic_recovery_since_s is None and
                (self._context_interruption_latched or lifecycle.owns_input or
                 lifecycle.state in {"start", "restart"})):
            self._strategic_recovery_since_s = timestamp_s
        since = self._strategic_recovery_since_s
        self._strategic_recovery_evidence = None if since is None else {
            "eligible": timestamp_s - since + 1e-9 >= self._strategic_interval_s,
            "state": lifecycle.state, "source_observation_id": observation_id,
            "elapsed_s": round(timestamp_s - since, 3),
            "controller_reason": str(getattr(lifecycle, "reason", "") or "")[:180],
            "previous_input_status": physical}

    def _stable_strategic_gameplay(self, lifecycle, active, observation_id, timestamp_s):
        active = active and lifecycle.state == "active" and lifecycle.action is None
        if not self._context_interruption_latched:
            return active

        if not active or lifecycle.active_evidence_current is not True:
            self._recovery_active_since_s = None
            return False
        recognition = self._start_restart.raw_recognition_for(observation_id)
        active_ocr = recognition is not None and recognition.state == "active"
        confirmed_handoff = bool(lifecycle.transition_confirmed)
        self._context_interruption_latched = False
        self._recovery_active_since_s = None
        self._pending_lifecycle_evidence.clear()
        self._emit_debug_event("gca_v4.lifecycle_recovery", {"state": "completed",
            "active_confirmation": ("ocr" if active_ocr else "cpu_transition"
                if confirmed_handoff else "current_active_evidence"),
            "observation_id": observation_id, "source_timestamp_s": timestamp_s,
            "score_context_generation": self._score_context_generation})
        return True

    def _invalidate_gameplay_context(self, observation_id, timestamp_s):
        previous_score = self._last_score
        self._strategic_executions.clear()
        self._clear_strategic_stagnation()
        self._strategic_progress_at_s = None
        self._score_context_generation += 1
        self._last_score = None
        self._last_measurements = None
        self._last_measurement_source_timestamp_s = None
        if self.strategy is not None:
            self.strategy.frames.clear()
            self.strategy.last_frame_at = float("-inf")
            self.strategy.last_applied_request_id = None
            self.strategy.invalidate_context(self._score_context_generation, preserve_deadline=True)
        from .episode_memory import expire_spatial_memory
        self._episode_memory = expire_spatial_memory(
            getattr(self, "_episode_memory", []))
        if self.behaviour is not None:
            self.behaviour.reset_episode_context()
        self._processed_measurement_ids.clear()
        self._processed_measurement_id_set.clear()
        self.explorer.reset_score_baseline(reason="lifecycle_recovery",
            source_observation_id=observation_id,
            source_timestamp_s=float(timestamp_s), previous_score=previous_score)
        self._emit_cpu_reward_debug_events()
        self._emit_debug_event("gca_v4.context_invalidated", {
            "reason": "lifecycle_recovery",
            "score_context_generation": self._score_context_generation,
            "source_observation_id": observation_id,
            "source_timestamp_s": float(timestamp_s),
            "visual_reference_source_observation_id": observation_id,
            "visual_reference_matches": [dict(row) for row in
                getattr(self._start_restart, "last_visual_reference_matches", ())],
            "start_reference_match": ({
                "source_observation_id": observation_id,
                "reference_observation_id": getattr(self._start_restart,
                    "_reference_start_observation_id", None),
                "similarity": getattr(self._start_restart,
                    "_last_start_reference_similarity", None),
                "matches": bool(getattr(self._start_restart,
                    "_last_start_reference_similarity", 0) >= getattr(
                        self._start_restart, "similarity_threshold", 1.0))}
                if getattr(self._start_restart,
                    "_last_start_reference_similarity", None) is not None else None)})

    @staticmethod
    def _behaviour_outcome_payload(outcome, *, action_id=None,
                                   source_observation_id=None):
        payload = {"state": "outcome", **dict(outcome or {})}
        payload["action_id"] = (payload.get("action_id") or action_id)
        payload["source_observation_id"] = source_observation_id
        return payload

    def _credit_behaviour_outcome(self, outcome, *, action_id=None):
        """Credit one confirmed, target-weighted movement outcome to its action arm."""
        if not isinstance(outcome, Mapping) or outcome.get("input_execution_completed") is not True:
            return False
        action_id = str(outcome.get("action_id") or action_id or "")
        record = getattr(self, "_action_records", {}).get(action_id)
        if (not action_id or not isinstance(record, Mapping) or
                record.get("status") != "completed" or record.get("arm") is None or
                ("learning_identity" in record and not record.get("dispatch_confirmed"))):
            return False
        signals = {"distance_improved": 1.0, "reached": .75,
            "no_progress": -.25, "movement_away": -1.0,
            "blocked_movement": -.75}
        weighted_signal = total_weight = 0.0
        target_ids = []
        associated_outcomes = []
        for row in outcome.get("outcomes") or ():
            if not isinstance(row, Mapping) or row.get("outcome") not in signals:
                continue
            priority = row.get("priority", 1.0)
            if (not isinstance(priority, (int, float)) or isinstance(priority, bool) or
                    not math.isfinite(float(priority)) or float(priority) <= 0):
                continue
            priority = min(1.0, float(priority))
            weighted_signal += priority * signals[row["outcome"]]
            total_weight += priority
            target_id = row.get("target_id")
            if target_id is not None:
                target_ids.append(target_id)
            associated_outcomes.append({"behaviour": row.get("behaviour"),
                "target_id": target_id, "descriptor": row.get("descriptor"),
                "outcome": row["outcome"],
                "priority": priority})
        if total_weight <= 0:
            return False
        identity = record.get("learning_identity", record.get("arm"))
        if identity is None:
            return False
        reward = weighted_signal / total_weight
        if not self.explorer._register_verified_execution(action_id, identity, record):
            return False
        if not self.explorer._credit_execution_reward(action_id, identity, reward,
                component="behaviour_progress", evidence_id="movement_outcome",
                resolves_failure=False):
            return False
        self.explorer.finalize_execution_rewards(now_s=float(
            record.get("completed_at_s") or getattr(getattr(self, "behaviour", None), "now", 0.0)))
        self._emit_debug_event("gcav4.behaviour_action_feedback", {
            "state": "applied", "action_id": action_id,
            "native_action_arm": record["arm"], "reward": .2 * reward,
            "outcomes": associated_outcomes,
            "target_ids": list(dict.fromkeys(target_ids))})
        return True

    def _confirmed_actions_between(self, start_s, end_s):
        if (not isinstance(start_s, (int, float)) or
                not isinstance(end_s, (int, float)) or float(end_s) <= float(start_s)):
            return []
        return [record for record in self._action_history
            if record.get("status") == "completed" and record.get("action_id") and
            record.get("score_generation", self._score_context_generation) == self._score_context_generation and
            isinstance(record.get("accepted_action", record.get("action")), Mapping) and
            isinstance(record.get("learning_identity", record.get("arm")), tuple) and
            ("learning_identity" not in record or record.get("dispatch_confirmed")) and
            float(record.get("started_at_s", float("inf"))) < float(end_s)
            and isinstance(record.get("completed_at_s"), (int, float))
            and float(record["completed_at_s"]) > float(start_s)
            and float(record["completed_at_s"]) <= float(end_s)]

    def _ucb_scores(self):
        total = sum(self.explorer.execution_counts.values())
        return {arm: self.explorer._ucb_value(arm, total) for arm in self.explorer.arms}

    def _emit_cpu_reward_debug_events(self):
        take_events = getattr(self.explorer, "take_score_debug_events", None)
        if not callable(take_events):
            return
        for event in take_events():
            if not isinstance(event, Mapping):
                continue
            payload = dict(event)
            event_type = payload.pop("event_type", "gcav4.score_reward_calculated")
            self._emit_debug_event(event_type, payload)

    @staticmethod
    def _arm_record(arm):
        if isinstance(arm, tuple):
            return [GcaV4GameplayMixin._arm_record(item) for item in arm]
        if isinstance(arm, list):
            return [GcaV4GameplayMixin._arm_record(item) for item in arm]
        return arm

    def _selection_score_diagnostics(self, scores, behaviour_scores=None, *,
            weight=0.0, selection_pool=None, ucb_preferred=None,
            feasible_ucb_preferred=None,
            combined_preferred=None, final_selected=None, selection_override=None,
            proposals=None):
        pool = list(selection_pool if selection_pool is not None else scores)
        pool_ucb = {arm: scores[arm] for arm in pool if arm in scores}
        pool_behaviour = {arm: behaviour_scores[arm] for arm in pool
            if behaviour_scores is not None and arm in behaviour_scores}
        normalized_ucb = normalize_scores(pool_ucb)
        normalized_behaviour = normalize_scores(pool_behaviour)
        has_behaviour = bool(pool_behaviour) and weight > 0
        candidates = []
        for arm, ucb_score in scores.items():
            score_in_pool = arm in pool
            behavior_score = (behaviour_scores.get(arm)
                if behaviour_scores is not None else None)
            combined = (normalized_ucb.get(arm, 0.0) +
                weight * normalized_behaviour.get(arm, 0.0)
                if has_behaviour and score_in_pool else
                float(ucb_score) if score_in_pool else None)
            proposal = proposals.get(arm) if proposals is not None else None
            step = proposal[0] if proposal else None
            candidates.append({"arm": self._arm_record(arm),
                "ucb_score": float(ucb_score),
                "ucb_normalized_score": (float(normalized_ucb.get(arm, 0.0))
                    if score_in_pool else None),
                "behaviour_score": (float(behavior_score)
                    if isinstance(behavior_score, (int, float)) else None),
                "behaviour_normalized_score": (float(normalized_behaviour.get(arm, 0.0))
                    if has_behaviour and score_in_pool else None),
                "combined_score": (float(combined) if combined is not None else None),
                "eligible": score_in_pool,
                "proposed_step": copy.deepcopy(step)})
        return {"ucb_preferred_arm": self._arm_record(ucb_preferred),
            "feasible_ucb_preferred_arm": self._arm_record(feasible_ucb_preferred),
            "combined_preferred_arm": self._arm_record(combined_preferred),
            "final_selected_arm": self._arm_record(final_selected),
            "selection_override": selection_override,
            "guidance_weight": float(weight),
            "selection_pool": [self._arm_record(arm) for arm in pool],
            "candidate_scores": candidates}

    def behaviour_choice(self, scores=None):
        """Prepare feasible native candidates and ask the CPU selector to choose."""
        controller = self.behaviour
        explorer = self.explorer
        viewport = self._viewport
        reactive = {"mode": "reactive", "keys": None, "route": ()}
        base_wait = {"keys": [], "mouse_buttons": [], "mouse_position": None,
            "wheel": 0, "duration_ms": 200, "wait": True}
        strategic, kinds, strategic_targets = controller.unlocalized_action(base_wait)
        if kinds and not strategic.get("stage_id") and "wait" not in kinds:
            strategic = {**strategic, "wait": False}
        targets = controller.targets() if controller.strategy else ()
        stage = controller._active_behaviour_stage() if controller.strategy else None
        stage_id = stage["id"] if stage is not None else None
        keys = getattr(self, "_gameplay_keys", set(explorer.brief.get("keys", ())))
        buttons = getattr(self, "_gameplay_mouse_buttons", set(explorer.brief.get("mouse_buttons", ())))
        # Explicit score overrides are used by isolated evaluation callers.
        if scores is not None and not hasattr(self, "_gameplay_keys"):
            keys = keys | {key for arm in scores if arm[0] == "keys" for key in arm[1]}

        def prepare(arm, step, behaviour, confidence, associated, nav, proposal_kinds):
            native = _merge_behaviour({"action": "mouse_move"} if arm[0] == "aim" else None,
                step, viewport)
            signature = _action_signature(_canonical_actions(native))
            if signature is None:
                return None
            identity = _learning_identity(signature, stage_id if proposal_kinds else None,
                associated, behaviours=proposal_kinds)
            movement = controller.movement_keys(step)
            blocked = bool(movement and controller.player is not None and
                controller._edge_blocked(controller.player.point, movement))
            feasible = (not blocked and set(signature[1]) <= keys and set(signature[2]) <= buttons
                and (signature[3] is None and not signature[4] or bool(buttons)))
            return ActionCandidate(arm, native, signature, identity, behaviour, confidence,
                associated, nav, feasible, step, proposal_kinds)

        fallback = prepare(("idle",), base_wait, 0., 0., (), reactive, ())
        candidates = []
        if kinds:
            direct = {**strategic, "wait": "wait" in kinds}
            arm = ("keys", tuple(sorted(direct["keys"]))) if direct["keys"] else ("idle",)
            proposal = prepare(arm, direct, stage.get("priority", 1.) if stage else 1.,
                max((row[2].confidence for row in strategic_targets), default=1.),
                strategic_targets, reactive, kinds)
            if proposal is not None:
                candidates.append(proposal)
        mandatory_direct = bool(candidates and candidates[0].feasible and strategic.get("stage_id"))
        nav_by_horizon = {}
        movement_required = bool(controller.player is not None and controller.strategy and
            (targets or controller.strategy.get("shoot")))
        operation_timings = getattr(self, "_step3_operation_timings", None)
        arms = list(scores if scores is not None else explorer.arms)
        for arm in (() if mandatory_direct else [key for key in arms if key != ("idle",)]):
            step = _arm_step(arm, explorer, self._game_info, viewport)
            if (not set(step.get("keys", ())) <= keys or
                    not set(step.get("mouse_buttons", ())) <= buttons or
                    not buttons and (step.get("mouse_position") is not None or step.get("wheel"))):
                continue
            movement = controller.movement_keys(step)
            if (movement and controller.player is not None and
                    controller._edge_blocked(controller.player.point, movement)):
                continue
            nav = reactive
            behaviour, quality, associated, proposed_kinds = 0., 0., (), ()
            if movement_required:
                if stage and targets and "duration_ms" in stage:
                    step["duration_ms"] = stage["duration_ms"]
                horizon = controller.expected_action_horizon(step)
                token = round(horizon, 3)
                if token not in nav_by_horizon:
                    started = time.perf_counter() if operation_timings is not None else None
                    nav_by_horizon[token] = controller.navigation_decision(targets, horizon)
                    _record_operation_duration(operation_timings, "spatial_analysis_ms", started)
                nav = nav_by_horizon[token]
                started = time.perf_counter() if operation_timings is not None else None
                step, behaviour, quality, proposed_kinds = controller.evaluate(step, targets,
                    navigation=nav, prediction_horizon=horizon)
                associated = controller.last_evaluated_targets
                _record_operation_duration(operation_timings, "behaviour_evaluation_ms", started)
            proposal = prepare(arm, step, behaviour, quality, associated, nav, proposed_kinds)
            if proposal is not None:
                candidates.append(proposal)
        if not mandatory_direct and (scores is None or ("idle",) in scores):
            candidates.append(fallback)
        route = [candidate for candidate in candidates if candidate.feasible and
            candidate.navigation_context.get("mode") in {"astar", "frontier"} and
            tuple(candidate.navigation_context.get("keys") or ()) and
            controller.movement_keys(candidate.step) ==
                tuple(candidate.navigation_context["keys"])]
        if route:
            candidates = [candidate for candidate in candidates
                if not controller.movement_keys(candidate.step) or candidate in route]
        applicable = {(kind, obj.semantic_class_id or descriptor)
            for candidate in candidates if candidate.feasible
            for kind, descriptor, obj, *_ in candidate.associated_targets}
        reliabilities = [value for key, value in controller.reliability.items() if key in applicable]
        reliability = sum(reliabilities) / len(reliabilities) if reliabilities else .7
        chosen, pool, raw, behaviours, weight = explorer.select_gameplay_candidate(
            candidates, getattr(self, "_guidance_weight", 2.4), reliability,
            fallback=fallback, score_override=scores,
            ablation=getattr(self, "_learning_ablation", None),
            use_ucb=getattr(self, "_architecture_variant", None) != "E03")
        self._last_guidance_weight = weight
        controller.navigation_plan = chosen.navigation_context
        preferred = pool[max(raw, key=raw.get)].proposed_arm
        diagnostic_scores = {row.proposed_arm: raw[index] for index, row in enumerate(pool)}
        diagnostic_behaviours = {row.proposed_arm: behaviours[index] for index, row in enumerate(pool)}
        return {"arm": chosen.proposed_arm, "step": chosen.step, "kinds": chosen.kinds,
            "targets": chosen.associated_targets, "navigation": chosen.navigation_context,
            "final_action": chosen.final_action, "action_signature": chosen.action_signature,
            "learning_identity": chosen.learning_identity,
            "score_diagnostics": self._selection_score_diagnostics(diagnostic_scores,
                diagnostic_behaviours, weight=weight, ucb_preferred=preferred,
                feasible_ucb_preferred=preferred, combined_preferred=chosen.proposed_arm,
                final_selected=chosen.proposed_arm, selection_override="none",
                proposals={row.proposed_arm: (row.step,) for row in pool})}

    def _decision(self, action, note):
        from harnesses.actions import ActionPlan
        operation_timings = getattr(self, "_step3_operation_timings", None)
        if isinstance(operation_timings, dict):
            self._emit_debug_event("gcav4.step3_operation_timings", {
                **{field: round(float(operation_timings.get(field, 0.0)), 3)
                    for field in _STEP3_OPERATION_TIMINGS},
                "source_observation_id": getattr(
                    self, "_step3_timing_observation_id", None)})
            self._step3_operation_timings = None
            pipeline_profile = getattr(self, "_step3_pipeline_profile", None)
            if isinstance(pipeline_profile, dict):
                self._emit_debug_event("gcav4.visual_pipeline_profile", {
                    **pipeline_profile, "source_observation_id": getattr(
                        self, "_step3_timing_observation_id", None)})
                self._step3_pipeline_profile = None
        canonical_actions = _canonical_actions(action)
        action_id = ((self._last_native_action.get("attempt_id")
            if isinstance(self._last_native_action, Mapping) else None)
            if canonical_actions else None)
        lifecycle = note == "lifecycle_recovery"
        mouse_buttons = ({"left"} if self._allow_lifecycle_clicks else set()) if lifecycle else (
            getattr(self, "_gameplay_mouse_buttons", ()))
        allow_mouse = (self._allow_lifecycle_clicks if lifecycle else
            bool(getattr(self, "_allow_mouse", False)))
        return type("V4Decision", (), {"controller_id": self.backend,
            "decision": Decision(plan=ActionPlan(actions=canonical_actions), note=note,
                provider_metadata={"agent_version": str(getattr(self, "agent_version",
                    self._config.get("gcav4_agent_version", "unknown"))), "source": note,
                    "gca_action_id": action_id,
                    "action_purpose": "lifecycle" if lifecycle else "gameplay",
                    "lifecycle_state": self._lifecycle_state,
                    "gcav4_control_permissions": {
                        "gameplay_keys": sorted(getattr(self, "_gameplay_keys", ())),
                        "lifecycle_keys": sorted(set(getattr(self, "_lifecycle_keys", ())) |
                            set(getattr(self, "_start_keys", ())) |
                            set(getattr(self, "_restart_keys", ()))),
                        "allow_mouse": allow_mouse,
                        "mouse_buttons": sorted(mouse_buttons)}})})()

    def _apply_strategic_measurements(self, parsed, source, observation, *, defer_credit=False):
        request_id = source.get("request_id")
        if request_id and request_id in self._processed_measurement_id_set:
            return dict(self._last_measurements or {})
        if request_id:
            if len(self._processed_measurement_ids) == self._processed_measurement_ids.maxlen:
                expired = self._processed_measurement_ids.popleft()
                self._processed_measurement_id_set.discard(expired)
            self._processed_measurement_ids.append(str(request_id))
            self._processed_measurement_id_set.add(str(request_id))
        old_score = self._last_score
        latest_measurements = self._last_measurements or {}
        old_measurements = latest_measurements
        source_id = source.get("source_observation_id")
        previous_basis = old_measurements.get("source_basis", {})
        if source_id and source_id == previous_basis.get("observation_id"):
            old_score = previous_basis.get("score")
            old_measurements = previous_basis.get("prior_measurements", {})
            source = {**previous_basis.get("intervals", {}), **{
                key: value for key, value in source.items() if value}}
        reported_score = parsed.get("score")
        reward = 0.0
        score_reward = 0.0
        indicator_rewards = {}
        score = reported_score
        if isinstance(score, (int, float)) and not isinstance(score, bool) and math.isfinite(float(score)):
            score = float(score)
            if old_score is not None:
                score_reward = max(-1.0, min(1.0,
                    (score - old_score) / self.explorer.score_reward_scale))
                reward += score_reward
            self._last_score = score
        else:
            score = self._last_score
        prior_values = {str(row.get("name", "")).casefold(): row.get("value") for row in
            old_measurements.get("indicator_values", ()) if isinstance(row, Mapping)}
        definitions = {str(row["name"]).casefold(): row for row in
            self._objective_indicators if isinstance(row, Mapping) and row.get("name")}
        indicator_values = {str(row.get("name", "")).casefold():
            {**dict(row), "name": str(row.get("name", "")).casefold()} for row in
            latest_measurements.get("indicator_values", ()) if isinstance(row, Mapping) and row.get("name")}
        prior_indicators = {str(row.get("name", "")).casefold(): row
            for row in old_measurements.get("indicator_values", ()) if isinstance(row, Mapping)}
        changes = {}
        indicator_intervals = {}
        attribution_intervals = []
        actions_by_indicator = {}
        action_count_by_indicator = {}
        normalized_measurements = {}
        indicator_evidence = {}
        for row in parsed.get("indicator_values", ()) or ():
            if isinstance(row, Mapping) and isinstance(row.get("name"), str):
                name = row["name"].casefold()
                normalized_measurements[name] = {
                    **normalized_measurements.get(name, {}), **dict(row), "name": name}
        for name, row in normalized_measurements.items():
            prior = prior_values.get(name)
            value = row.get("value")
            if value is None:
                value = indicator_values.get(name, {}).get("value", prior)
            elif isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value)):
                value = float(value)
            else:
                value = prior
            max_value = row.get("max_value")
            old_row = indicator_values.get(name, {})
            if max_value is None:
                max_value = old_row.get("max_value")
            incoming = dict(row)
            incoming["name"] = name
            if incoming.get("observed_at_s") is None:
                incoming.pop("observed_at_s", None)
            indicator_values[name] = {**old_row, **incoming, "value": value,
                "max_value": max_value}
            source_time = source.get("source_timestamp_s")
            prior_time = prior_indicators.get(name, {}).get("observed_at_s")
            declared_intervals = source.get("indicator_measurement_intervals") or {}
            declared_interval = next((value for key, value in declared_intervals.items()
                if str(key).casefold() == name), None)
            if (isinstance(row.get("value"), (int, float)) and
                    not isinstance(row.get("value"), bool) and math.isfinite(float(row["value"])) and
                    isinstance(source_time, (int, float)) and
                    math.isfinite(float(source_time))):
                if (isinstance(declared_interval, (list, tuple)) and len(declared_interval) == 2
                        and all(isinstance(value, (int, float)) and math.isfinite(float(value))
                                for value in declared_interval)):
                    interval_for_indicator = [float(declared_interval[0]),
                        float(declared_interval[1])]
                elif isinstance(prior_time, (int, float)) and math.isfinite(float(prior_time)):
                    interval_for_indicator = [float(prior_time), float(source_time)]
                else:
                    interval_for_indicator = None
                if interval_for_indicator is not None:
                    indicator_intervals[name] = interval_for_indicator
                    indicator_actions = self._confirmed_actions_between(*interval_for_indicator)
                    actions_by_indicator[name] = [item["action_id"] for item in indicator_actions]
                    action_count_by_indicator[name] = len(indicator_actions)
                indicator_values[name]["observed_at_s"] = float(source_time)
            if not isinstance(prior, (int, float)):
                continue
            if (not isinstance(row.get("value"), (int, float)) or isinstance(row.get("value"), bool)
                    or not math.isfinite(float(row["value"]))):
                continue
            definition = definitions.get(name, {})
            reward_semantics = definition.get("reward_semantics") or {}
            if getattr(self, "strategic_prompt_variant", "v8") != "v9" and not reward_semantics:
                reward_semantics = {"direction": "increase"}
            if definition.get("semantic_status") == "uncertain":
                reward_semantics = {}
            progress = self.explorer._objective_progress(prior, value, reward_semantics)
            if progress is not None:
                indicator_rewards[name] = progress
                reward += progress
                indicator_evidence[name] = {"indicator_name": name, "previous_value": prior,
                    "current_value": value, "reward_semantics": reward_semantics,
                    "indicator_kind": definition.get("kind", "resource"),
                    "measurement_interval": indicator_intervals.get(name)}
                if definition.get("purpose") == "survival_resource" and value < prior:
                    indicator_evidence[name]["progress_attribution"] = "resource_cost"
            changes[name] = float(value) - float(prior)
        old_failures = set(old_measurements.get("gameplay_failures", ()) or ())
        new_failures = set(parsed.get("gameplay_failures", ()) or ()) - old_failures
        failure_reward = -min(0.5, 0.15 * len(new_failures)) if new_failures else 0.0
        reward += failure_reward
        interval = source.get("measurement_interval_s")
        if (isinstance(interval, (list, tuple)) and len(interval) == 2 and
                all(isinstance(value, (int, float)) for value in interval)):
            attribution_intervals.append((float(interval[0]), float(interval[1])))
        attribution_intervals.extend(tuple(map(float, value)) for value in
            indicator_intervals.values() if isinstance(value, (list, tuple)) and
            len(value) == 2 and all(isinstance(item, (int, float)) for item in value))
        confirmed = self._confirmed_actions_between(*(interval or (None, None)))
        failure_start = old_measurements.get("failure_assessed_at_s",
            old_measurements.get("measurement_source_timestamp_s"))
        failure_end = source.get("source_timestamp_s")
        failure_interval = (failure_start, failure_end)
        failure_actions = self._confirmed_actions_between(*failure_interval)
        if isinstance(failure_start, (int, float)) and isinstance(failure_end, (int, float)):
            attribution_intervals.append(failure_interval)
        interval_actions = {action["action_id"]: action for start, end in attribution_intervals
            for action in self._confirmed_actions_between(start, end)}
        policies_by_id = {action.get("policy_id") or action.get("policy", ""):
            action.get("policy", "") for action in self._action_history
            if not action.get("lifecycle") and any(start <= action["started_at_s"] < end or
                action["action_id"] in interval_actions for start, end in attribution_intervals)}
        policies = [{"id": key, "objective": value} for key, value in sorted(policies_by_id.items())]
        discovered_indicators = parsed.get("objective_indicators", ()) or ()
        if discovered_indicators:
            merged_indicators = {
                str(row.get("name", "")).casefold(): dict(row)
                for row in self._objective_indicators
                if isinstance(row, Mapping) and isinstance(row.get("name"), str)
            }
            for row in discovered_indicators:
                if isinstance(row, Mapping) and isinstance(row.get("name"), str):
                    normalized = dict(row)
                    normalized["name"] = row["name"].casefold()
                    merged_indicators[row["name"].casefold()] = normalized
        else:
            merged_indicators = {
                str(row.get("name", "")).casefold(): dict(row)
                for row in self._objective_indicators
                if isinstance(row, Mapping) and isinstance(row.get("name"), str)
            }
        for key, row in merged_indicators.items():
            row["name"] = key
        self._objective_indicators = list(merged_indicators.values())[:24]
        score_observed_at = (source.get("source_timestamp_s")
            if isinstance(reported_score, (int, float)) and not isinstance(reported_score, bool)
                and math.isfinite(float(reported_score))
            else latest_measurements.get("score_observed_at_s"))
        source_basis = {"observation_id": source_id, "score": old_score,
            "prior_measurements": {key: old_measurements[key] for key in (
                "indicator_values", "score_observed_at_s", "gameplay_failures",
                "failure_assessed_at_s", "measurement_source_timestamp_s") if key in old_measurements},
            "intervals": {key: source[key] for key in (
                "measurement_interval_s", "indicator_measurement_intervals") if key in source}}
        self._last_measurements = {"score": score, "source_basis": source_basis,
            "score_observed_at_s": score_observed_at,
            "measurement_source_timestamp_s": source.get("source_timestamp_s"),
            "indicator_values": list(indicator_values.values()),
            "failure_observed_at_s": (source.get("source_timestamp_s")
                if new_failures else old_measurements.get("failure_observed_at_s")),
            "failure_assessed_at_s": (source.get("source_timestamp_s")
                if isinstance(source.get("source_timestamp_s"), (int, float)) and
                math.isfinite(float(source["source_timestamp_s"]))
                else old_measurements.get("failure_assessed_at_s")),
            "gameplay_failures": list(parsed.get("gameplay_failures", ()) or ()),
            "policy_feedback": {"policies": policies, "ambiguous_policy": len(policies) > 1,
                "source_observation_id": source_id,
                "source_timestamp_s": source.get("source_timestamp_s"),
                "score_causality": "unknown",
                "score_change": score - old_score if reported_score is not None and
                    old_score is not None and score is not None else None,
                "indicator_changes": changes, "new_failures": sorted(new_failures),
                "execution_ids": list(interval_actions),
                "execution_outcomes": [{"execution_id": key, "status": action["status"],
                    "outcome": self.behaviour.action_outcomes.get(key)}
                    for key, action in interval_actions.items()]}}
        resource_names = {str(row.get("name", "")).casefold() for row in self._objective_indicators
            if isinstance(row, Mapping) and row.get("kind") == "resource"}
        resource_changes = {name: delta for name, delta in changes.items()
            if name in resource_names}
        score_delta = (float(score) - float(old_score)
            if isinstance(reported_score, (int, float)) and not isinstance(reported_score, bool)
                and math.isfinite(float(reported_score)) and old_score is not None else None)
        if score_delta is not None:
            actions_by_indicator["score"] = [item["action_id"] for item in confirmed]
            action_count_by_indicator["score"] = len(confirmed)
        result = {**{key: value for key, value in self._last_measurements.items()
            if key != "source_basis"}, "reported_score": reported_score,
            "measurement_source_timestamp_s": source.get("source_timestamp_s"),
            "score_delta": score_delta,
            "indicator_changes": changes,
            "resource_indicator_changes": resource_changes,
            "measurement_interval_s": interval,
            "attributed_action_ids": [item["action_id"] for item in confirmed],
            "indicator_measurement_intervals": indicator_intervals,
            "attributed_action_ids_by_indicator": actions_by_indicator,
            "action_count_by_indicator": action_count_by_indicator,
            "reward": float(reward),
            "source_observation_id": source.get("source_observation_id") or request_id,
            "failure_action_ids": [item["action_id"] for item in failure_actions],
            "failure_component": failure_reward,
            "indicator_evidence": indicator_evidence}
        result["uncertain_indicator_semantics"] = sorted(name for name, definition in definitions.items()
            if definition.get("semantic_status") == "uncertain")
        if not defer_credit:
            self._credit_strategic_measurements(result)
        for start, end in set(attribution_intervals):
            for action_record in self._confirmed_actions_between(start, end):
                if float(action_record["completed_at_s"]) <= end:
                    action_record["measurement_processed"] = True
        self._evict_action_records()
        if parsed.get("gameplay_plan"):
            self._gameplay_plan = parsed["gameplay_plan"]
        return result

    def _credit_strategic_measurements(self, measurements, target_feedback=()):
        source = str(measurements.get("source_observation_id") or
            measurements.get("measurement_source_timestamp_s"))
        causal_attribution = {}
        def attributed(ids, indicator):
            records = [self._action_records[key] for key in dict.fromkeys(ids)
                if key in self._action_records and
                    self._action_records[key].get("status") == "completed"]
            if len(records) > 1:
                verified = {row.get("action_id") for row in target_feedback
                    if row.get("achievement_confirmed") and any(
                        indicator in row.get(field, {}) for field in (
                            "attributed_indicator_changes", "attributed_resource_indicator_changes"))}
                records = [record for record in records if record["action_id"] in verified]
            if len(records) != 1:
                return ()
            record = records[0]
            identity = record.get("learning_identity", record.get("arm"))
            if identity is None or ("learning_identity" in record and not record.get("dispatch_confirmed")):
                return ()
            causal_attribution[indicator or "failure"] = record["action_id"]
            return ({**record, "arm": identity, "execution_id": record["action_id"],
                "physical_execution_status": "completed"},)

        if measurements.get("reported_score") is not None and measurements.get("score_delta") is not None:
            self.explorer._score_reward([{"verified_score_delta": measurements["score_delta"],
                "source_observation_id": source, "verified_executions": attributed(
                    measurements.get("attributed_action_ids", ()), "score")}], True)
        changes = [{**row, "source_observation_id": source, "executions": attributed(
            measurements.get("attributed_action_ids_by_indicator", {}).get(name, ()), name)}
            for name, row in measurements.get("indicator_evidence", {}).items()]
        for execution_id, outcome in self.explorer._indicator_execution_rewards(changes).items():
            self.explorer._credit_objective_evidence(execution_id, outcome)
        failure = measurements.get("failure_component")
        for execution in attributed(measurements.get("failure_action_ids", ()), None) if failure else ():
            identity, execution_id = execution["arm"], execution["execution_id"]
            if self.explorer._register_verified_execution(execution_id, identity, execution):
                self.explorer._credit_execution_reward(execution_id, identity, failure,
                    component="failure", evidence_id=source)
        measurements["causal_attribution"] = causal_attribution
        self.explorer.finalize_execution_rewards(now_s=float(
            measurements.get("measurement_source_timestamp_s") or 0.0))

    def _emit_player_localization_diagnostics(self, observation, source_id,
            action_id=None):
        if not self.debug_dump_enabled:
            return
        diagnostics = getattr(self.behaviour, "last_localization_diagnostics", None)
        if not isinstance(diagnostics, Mapping):
            return
        payload = {**getattr(self.behaviour, "last_detection_metrics", {}),
            **dict(diagnostics), "source_observation_id": source_id,
            "screenshot_observation_id": source_id,
            "screenshot_storage_event": "observation.captured",
            "captured_at_monotonic_s": getattr(
                observation, "captured_at_monotonic_s", None)}
        self._emit_debug_event("gcav4.perception_stage_detail", payload,
            observation_id=source_id, action_id=action_id)

    def _emit_debug_event(self, event_type, payload, *, observation_id=None,
            action_id=None):
        writer = getattr(self, "debug_dump_writer", None)
        if writer is not None:
            try:
                writer.submit_event(event_type, dict(payload), elapsed_s=float(
                    getattr(self, "_last_observation_time", 0.0)),
                    observation_id=observation_id, action_id=action_id)
            except Exception:
                pass
        trace_writer = getattr(self, "_trace_writer", None)
        if trace_writer is not None:
            try:
                trace_writer.emit(event_type, dict(payload), elapsed_s=float(
                    getattr(self, "_last_observation_time", 0.0)),
                    correlations={key: value for key, value in {
                        "observation_id": observation_id, "action_id": action_id}.items()
                        if value is not None}, critical=False)
            except Exception:
                pass


def _physical_status(observation):
    outcome = getattr(observation, "action_outcome", None)
    if outcome is None:
        return "unavailable"
    status = getattr(outcome, "program_status", None)
    if status:
        return {"success": "completed", "complete": "completed", "completed": "completed",
                "failed": "failed", "error": "failed", "cancelled": "failed",
                "interrupted": "failed", "running": "pending", "pending": "pending"}.get(
                    str(status).casefold(), "unavailable")
    if getattr(outcome, "errors", ()):
        return "failed"
    completed = getattr(outcome, "completed", None)
    return "completed" if completed is True else "failed" if completed is False else "unavailable"


def _arm_step(arm, explorer, info, viewport):
    if not arm or arm[0] == "idle":
        return {"keys": [], "mouse_buttons": [], "mouse_position": None, "wheel": 0,
                "duration_ms": 200}
    keys, buttons, point = [], [], None
    if arm[0] == "keys":
        keys = list(arm[1])
    elif arm[0] == "aim":
        point = (float(arm[1][0]), float(arm[1][1]))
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


def _action_step(action, viewport):
    if not action:
        return {"keys": [], "mouse_buttons": [], "mouse_position": None,
                "wheel": 0, "duration_ms": 200}
    return {"keys": list(action.get("keys", ())),
        "mouse_buttons": list(action.get("buttons", ())),
        "mouse_position": ([action["x"] / viewport[0], action["y"] / viewport[1]]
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
        if arm[0] == "aim":
            action["action"] = "mouse_move"
    return action if action["keys"] or action.get("buttons") or arm[0] == "aim" else None


def _merge_behaviour(action, step, viewport):
    if step.get("wait"):
        return {"action": "wait", "duration_ms": step["duration_ms"]}
    if step.get("wheel") and not (step.get("keys") or step.get("mouse_buttons")):
        return {"action": "scroll", "wheel": step["wheel"]}
    if not action:
        action = {}
    merged = dict(action)
    merged["duration_ms"] = step.get("duration_ms", merged.get("duration_ms", 200))
    merged["keys"] = list(step.get("keys", ()))
    buttons = list(step.get("mouse_buttons", ()))
    # The step describes the complete held-button set. Empty means release.
    merged["buttons"] = buttons
    point = step.get("mouse_position")
    if point is not None:
        merged["x"], merged["y"] = _viewport_point(point, viewport)
    else:
        merged.pop("x", None)
        merged.pop("y", None)
        merged.pop("action", None)
    return merged if (merged.get("keys") or merged.get("buttons") or
        merged.get("action") == "mouse_move") else None


def _viewport_point(point, viewport):
    width, height = max(1, int(viewport[0])), max(1, int(viewport[1]))
    x = max(0.0, min(1.0, float(point[0])))
    y = max(0.0, min(1.0, float(point[1])))
    return (max(0, min(width - 1, int(x * width))),
        max(0, min(height - 1, int(y * height))))


def _lifecycle_action(action, viewport):
    keys = list(action.get("keys", ()))
    buttons = list(action.get("buttons", ()))
    result = {"keys": keys, "duration_ms": max(50, int(action.get("duration_ms", 100)))}
    if buttons:
        result["buttons"] = buttons
    point = action.get("mouse_position")
    if point is not None:
        result["x"], result["y"] = _viewport_point(point, viewport)
    return result


def _canonical_actions(action):
    canonical_actions = []
    if action:
        if action.get("action") == "scroll":
            canonical_actions = [{"action": "scroll", "delta_x": 0,
                "delta_y": action["wheel"]}]
        elif action.get("action") == "wait":
            canonical_actions = [{"action": "wait",
                "duration": float(action["duration_ms"]) / 1000}]
        elif (action.get("action") == "mouse_move" and not action.get("keys") and
                not action.get("buttons")):
            canonical_actions = [{"action": "mouse_move", "x": int(action.get("x", 0)),
                "y": int(action.get("y", 0)),
                "duration": float(action.get("duration_ms", 80)) / 1000}]
        elif action.get("buttons") and not action.get("keys"):
            canonical_actions = [{"action": "click", "x": int(action.get("x", 0)),
                "y": int(action.get("y", 0)), "button": button,
                "duration": float(action.get("duration_ms", 100)) / 1000}
                for button in action["buttons"]]
        elif action.get("keys") or action.get("buttons"):
            canonical_actions = [{"action": "press_keys", "keys": list(action.get("keys", ())),
                "buttons": list(action.get("buttons", ())),
                "duration": float(action.get("duration_ms", 200)) / 1000,
                **({"x": int(action["x"]), "y": int(action["y"])}
                   if action.get("x") is not None and action.get("y") is not None else {})}]
    return canonical_actions

def _action_signature(actions):
    if not actions:
        return None
    first = actions[0]
    kind = first.get("action")
    if kind not in {"press_key", "press_keys", "click", "mouse_move", "wait", "scroll"}:
        return None
    if len(actions) > 1 and any(kind != "click" or any(
            row.get(field) != first.get(field) for field in ("action", "x", "y", "duration"))
            for row in actions):
        return None
    keys = first.get("keys", ()) or ([first["key"]] if first.get("key") else ())
    buttons = (tuple(row.get("button", "left") for row in actions) if kind == "click"
        else tuple(first.get("buttons", ())))
    position = ((int(first["x"]), int(first["y"]))
        if first.get("x") is not None and first.get("y") is not None else None)
    duration = round(float(first.get("duration", 0 if kind == "scroll" else .2)) * 1000)
    wheel = first.get("wheel", first.get("delta_y", 0))
    return kind, tuple(sorted(set(keys))), buttons, position, wheel, duration


def _learning_identity(signature, stage_id, targets, applicable_targets=None, *, behaviours=()):
    if signature is None:
        return None
    context_rows = targets if applicable_targets is None else applicable_targets
    associations = {(kind, obj.semantic_class_id or "") for kind, _, obj, *_ in context_rows}
    associations.update((kind, "") for kind in behaviours
        if all(existing != kind for existing, _ in associations))
    context = (stage_id, tuple(sorted(associations)))
    point = signature[3]
    if point is not None:
        matches = {obj.semantic_class_id for _, _, obj, *_ in targets
            if obj.semantic_class_id and obj.component_id is not None and
                (tuple(map(int, obj.point)) == point or obj.bbox is not None and
                    obj.bbox[0] <= point[0] < obj.bbox[0] + obj.bbox[2] and
                    obj.bbox[1] <= point[1] < obj.bbox[1] + obj.bbox[3])}
        if len(matches) == 1:
            signature = (*signature[:3], next(iter(matches)), *signature[4:])
    return signature, context

def _wrapped_action_signature(actions, proposed):
    """Read one confirmed GGA input slice without assuming its inputs matched."""
    if len(actions) != 1 or actions[0].get("action") not in {"gamescaling_chunk", "lumine_chunk"}:
        return None
    wrapper = actions[0]
    steps = wrapper.get("steps", ())
    if not steps or ("slice_index" not in wrapper and len(steps) != 1):
        return None
    index = wrapper.get("slice_index", 0)
    if type(index) is not int or not 0 <= index < len(steps):
        return None
    step = steps[index]
    if not isinstance(step, Mapping) or type(step.get("duration_ms")) not in {int, float}:
        return None
    keys = tuple(sorted(set(step.get("keys", ()))))
    buttons = tuple(step.get("buttons", ()))
    point = ((int(step["x"]), int(step["y"]))
        if step.get("x") is not None and step.get("y") is not None else None)
    wheel = int(step.get("wheel", 0))
    if keys:
        kind = "press_keys"
    elif buttons:
        kind = "click"
    elif wheel:
        kind = "scroll"
    elif point is not None:
        kind = "mouse_move"
    elif proposed and proposed[0] == "wait":
        kind = "wait"
    else:
        return None
    return kind, keys, buttons, point, wheel, round(step["duration_ms"])


def _dispatch_matches(events, signature):
    """Check observed input edges for an adapter-wrapped native action."""
    keys = {row.get("key") for row in events if row.get("event") == "keydown"}
    buttons = tuple(dict.fromkeys(row.get("button") for row in events
        if row.get("event") == "mousedown"))
    positions = {(row["client_x"], row["client_y"]) for row in events
        if row.get("event") in {"mousemove", "mousedown"} and
            row.get("client_x") is not None and row.get("client_y") is not None}
    return (keys == set(signature[1]) and buttons == signature[2] and
        (positions == {signature[3]} if signature[3] is not None else not positions))
