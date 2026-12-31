"""V4 observation-to-native-action gameplay loop."""
from __future__ import annotations

import asyncio
import copy
import csv
from collections import deque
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
from agents._gcav4.behaviour import combine_scores, _component_id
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
        self._lifecycle_observed_action_ids = set()
        self._processed_measurement_ids = deque(maxlen=128)
        self._processed_measurement_id_set = set()
        self._lifecycle_state = "unknown"
        self._ocr_task = None
        self._ocr_process = None
        self._ocr_source = None
        self._ocr_results: dict[str, dict[str, Any]] = {}
        self._ocr_image = None
        self._ocr_timestamp_s = None
        self._ocr_terminal_sources: set[str] = set()
        self._last_ocr_submitted_at = float("-inf")
        self._metrics = {}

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
    def _prepare_tesseract_image(image_bytes: bytes) -> tuple[int, int, bytes]:
        with Image.open(io.BytesIO(image_bytes)) as source:
            width, height = source.size
            prepared = ImageOps.autocontrast(source.convert("L")).point(
                lambda value: 255 if value > 160 else 0)
            buffer = io.BytesIO()
            prepared.save(buffer, format="PNG")
            return width, height, buffer.getvalue()

    @staticmethod
    def _interpret_tesseract_output(stdout: bytes, image_bytes: bytes,
                                    viewport: tuple[int, int]) -> dict[str, Any]:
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
        grounded = _ground_ocr_button_labels_in_visual_rectangles(boxes, image_bytes)
        recognition = _classify_lifecycle(" ".join(words), grounded, viewport)
        return {"state": recognition.state, "text": recognition.text,
            "button_coordinates_normalized": list(recognition.button) if recognition.button else None,
            "button_regions_normalized": [{"label": label, "bbox": list(box)}
                for label, box in recognition.button_regions_normalized],
            "start_key": recognition.start_key, "restart_key": recognition.restart_key}

    @staticmethod
    def _tesseract(image_bytes: bytes, executable: str) -> dict[str, Any]:
        """Recognize lifecycle text and word boxes from one screenshot."""
        width, height, ocr_bytes = GcaV4GameplayMixin._prepare_tesseract_image(image_bytes)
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
            image_bytes, (width, height))

    async def _tesseract_async(self, image_bytes: bytes, executable: str) -> dict[str, Any]:
        """Run lifecycle OCR with a cancellable subprocess owned by this episode."""
        width, height, ocr_bytes = await asyncio.to_thread(
            self._prepare_tesseract_image, image_bytes)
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
            image_bytes, (width, height))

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
        self._ocr_image = self._ocr_timestamp_s = None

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
        self._ocr_timestamp_s = float(observation.t)
        self._emit_debug_event("gcav4.lifecycle_ocr", {"state": "started",
            "source_observation_id": source_id, "backend": "tesseract"})
        self._ocr_task = asyncio.create_task(self._tesseract_async(
            bytes(image), self._tesseract_executable),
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
        source_timestamp_s = getattr(self, "_ocr_timestamp_s", None)
        self._ocr_timestamp_s = None
        self._ocr_task = None
        try:
            result = task.result()
            self._ocr_results[str(source)] = {"lifecycle": result,
                "source_image_bytes": source_image, "source_observation_id": str(source),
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
            return self._decision(None, "empty_observation")
        image = bytes(image or b"")
        if not image:
            return self._decision(None, "empty_observation")
        if (self.debug_dump_enabled and self.debug_dump_writer is not None and
                not isinstance(getattr(observation, "image_bytes", None),
                    (bytes, bytearray))):
            self._capture_debug_observation(observation, image_bytes=image)
        decode_started_at = (time.perf_counter()
            if self._step3_operation_timings is not None else None)
        try:
            with Image.open(io.BytesIO(image)) as current_frame:
                current_frame.load()
                decoded_frame = current_frame.convert("RGB")
                self._viewport = tuple(map(int, decoded_frame.size))
        except Exception:
            _record_operation_duration(self._step3_operation_timings,
                "screenshot_decode_ms", decode_started_at)
            return self._decision(None, "empty_observation")
        _record_operation_duration(self._step3_operation_timings,
            "screenshot_decode_ms", decode_started_at)
        self._game_info["width"], self._game_info["height"] = self._viewport
        self._harvest_lifecycle_ocr()
        self._submit_lifecycle_ocr(observation, image)
        source_id = str(getattr(observation, "observation_id", "") or "")
        ocr = next(reversed(self._ocr_results.values()), None)
        previous = self._last_native_action
        previous_record = (self._action_records.get(previous.get("attempt_id"), {})
            if isinstance(previous, Mapping) else {})
        prior_execution_status = previous_record.get("status")
        physical = _physical_status(observation)
        physical = self._resolve_action_feedback(previous, physical, float(observation.t),
            getattr(observation, "action_outcome", None))
        stage_started_at = time.perf_counter()
        lifecycle = self._start_restart.observe(image,
            elapsed_s=float(observation.t), observation_id=source_id or None,
            instructions=str(self._game_info.get("controls", "") or "") + " " +
                str(self._game_info.get("description", "") or ""),
            allowed_keys=tuple(self._allowed_keys),
            lifecycle_keys=tuple(self._lifecycle_keys),
            start_keys=tuple(self._start_keys), restart_keys=tuple(self._restart_keys),
            allow_mouse=self._allow_mouse,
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
            decoded_image=decoded_frame)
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
            self._emit_debug_event("gca_v4.lifecycle_recovery", {"state": "completed",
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
            terminal_outcome = self.behaviour.observe(image, float(observation.t),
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
            terminal_cpu_observation = type("CpuObservation", (), {"image": image,
                "elapsed_s": float(observation.t), "info": {**self._game_info,
                    **(observation.public_info or {})},
                "last_action": getattr(observation, "previous_result", None) or {},
                "observation_id": source_id,
                "episode_id": getattr(observation, "episode_id", None)})()
            self.explorer.observe(terminal_cpu_observation, reward_eligible=False,
                action_had_input=bool(previous.get("action") and
                    physical == "completed"), execution_id=action_id,
                execution_arm=previous.get("arm"))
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
            transition_outcome = self.behaviour.observe(image, float(observation.t),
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
            cpu_observation = type("CpuObservation", (), {"image": image,
                "elapsed_s": float(observation.t), "info": {**self._game_info,
                    **(observation.public_info or {})},
                "last_action": getattr(observation, "previous_result", None) or {},
                "observation_id": source_id,
                "episode_id": getattr(observation, "episode_id", None)})()
            self.explorer.observe(cpu_observation,
                reward_eligible=(lifecycle.state == "active"),
                action_had_input=bool(previous.get("action") and physical == "completed"),
                execution_id=str(previous["attempt_id"]),
                execution_arm=previous.get("arm"))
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
        elif lifecycle.state == "active" and not bool(
                getattr(lifecycle, "transition_confirmed", False)):
            self._context_interruption_latched = False
        self._lifecycle_state = lifecycle.state
        # Unknown is not enough to send a first strategy request: an unverified
        # start screen can also have an unknown lifecycle classification. Accept
        # only the controller's confirmed active state or an explicit handoff.
        active = (not lifecycle.owns_input and
            (lifecycle.state == "active" or
                bool(getattr(lifecycle, "transition_confirmed", False))) and
            getattr(lifecycle, "active_evidence_current", True) is not False and
            (getattr(lifecycle, "active_observation_id", None) in {None, source_id}))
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

        cpu_observation = type("CpuObservation", (), {"image": image,
            "elapsed_s": float(observation.t), "info": {**self._game_info,
                **(observation.public_info or {})},
            "last_action": getattr(observation, "previous_result", None) or {},
            "observation_id": source_id,
            "episode_id": getattr(observation, "episode_id", None)})()
        if not transition_cpu_observed:
            stage_started_at = time.perf_counter()
            outcome = self.behaviour.observe(image, float(observation.t),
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
        request = getattr(self.strategy, "source", None)
        measurement_started = getattr(self.behaviour,
            "strategic_measurement_started", None)
        if isinstance(request, Mapping) and callable(measurement_started):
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
                    physical == "completed"),
                execution_id=(str(previous.get("attempt_id"))
                    if isinstance(previous, Mapping) and previous.get("attempt_id") else None),
                execution_arm=(previous.get("arm") if isinstance(previous, Mapping) else None))
            self._credit_behaviour_outcome(outcome,
                action_id=(previous.get("attempt_id")
                    if isinstance(previous, Mapping) else None))
            self._emit_cpu_reward_debug_events()
            self._emit_decision_stage_timing("cpu_reward_observation", stage_started_at, source_id)
        prior_strategy = copy.deepcopy(self.behaviour.strategy)
        prior_request_id = getattr(self.strategy, "last_applied_request_id", None)
        self._harvest_strategic_response(observation)
        response_applied = (getattr(self.strategy, "last_applied_request_id", None) !=
            prior_request_id)
        if response_applied and active and (self.behaviour.player is None or
                (prior_strategy or {}).get("player") !=
                    (self.behaviour.strategy or {}).get("player")):
            # The response may establish or change player localization. Refresh
            # perception on the same screenshot before selecting the next action;
            # the previous-action outcome was already processed under old guidance.
            stage_started_at = time.perf_counter()
            self.behaviour.observe(image, float(observation.t),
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
        self._publish_strategic_scheduler_snapshot(observation, active_gameplay=active)
        if isinstance(previous, Mapping) and self._action_records.get(
                previous.get("attempt_id"), {}).get("status") == "pending":
            return self._decision(None, "execution_pending")
        if self.behaviour.settling:
            return self._decision(None, "movement_settling")
        else:
            if not self.behaviour.strategy:
                self.explorer.restrict_active_keys(self._gameplay_keys,
                    discrete_movement=self._initial_discrete_movement)
            arm_scores = self._ucb_scores()
            stage_started_at = time.perf_counter()
            selection = self.behaviour_choice(arm_scores)
            self._emit_decision_stage_timing("cpu_action_selection", stage_started_at, source_id)
            chosen_arm = selection["arm"]
        native = _arm_action(chosen_arm, self.explorer, self._game_info, self._viewport)
        step = selection["step"]
        kinds = selection["kinds"]
        native = _merge_behaviour(native, step, self._viewport)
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
                source_observation_id=source_id)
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
            self.explorer.record_execution_attempt(action_id, chosen_arm)
            movement_selected = bool(self.behaviour.movement_keys(step))
            if selection.get("targets") and movement_selected:
                navigation = selection.get("navigation", {})
                self._emit_debug_event("gcastarter.target_navigation", {
                    "state": "move", "movement_selected": True,
                    "navigation_mode": navigation.get("mode", "reactive"),
                    "navigation_route_cells": len(navigation.get("route", ())),
                    "planned_control_keys": list(navigation.get("keys") or ()),
                    "selected_control_keys": list(self.behaviour.movement_keys(step)),
                    "target_id": selection["targets"][0][2].id,
                    "action_id": action_id, "source_observation_id": source_id})
        else:
            self._last_native_action = None
        self._emit_debug_event("gcav4.action_selection", {
            "mechanism": "ucb_plus_behaviour" if self.behaviour.strategy else "ucb",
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
            "action_id": (action_id if native else None),
            **selection.get("score_diagnostics", {}),
            "observation_id": source_id})
        targets = self.behaviour.targets()
        self._emit_debug_event("gca_v4.behaviour", {"state": "guided" if kinds else "exploring",
            "player_located": self.behaviour.player is not None,
            "localization_eligible": bool(active),
            "localization_source": self.behaviour.localization_source,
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
                         lifecycle=False, source_observation_id=None):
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
        record = {"action_id": str(action_id), "action": dict(action or {}),
            "arm": arm, "step": step, "started_at_s": float(started_at_s),
            "source_observation_id": source_observation_id,
            "duration_ms": float((action or {}).get("duration_ms", 200)),
            "measurement_processed": False,
            "execution_evidence_received": False,
            "status": "pending", "completed_at_s": None, "lifecycle": lifecycle}
        self._action_history.append(record)
        self._action_records[key] = record
        self._evict_action_records()
        self._emit_debug_event("gca_v4.action_proposed", {
            "state": "selected", "action_id": key,
            "action": dict(record.get("action") or {}),
            "source_observation_id": source_observation_id,
            "lifecycle": bool(lifecycle)})
        return record

    def _resolve_action_feedback(self, previous, physical, now_s, action_outcome=None):
        if not isinstance(previous, Mapping):
            return "unavailable"
        action_id = previous.get("attempt_id")
        record = self._action_records.get(action_id)
        if record is None:
            return physical
        self._emit_named_action_dispatch(record, action_outcome)
        source_id = record.get("source_observation_id")
        expected_id = record.get("action_id")
        for event in (getattr(action_outcome, "input_events", ()) or ()):
            if not isinstance(event, Mapping):
                continue
            event_source = event.get("pre_action_observation_id",
                event.get("source_observation_id"))
            if (expected_id is not None and
                    str(event.get("gca_action_id") or "") == str(expected_id) and
                    source_id and event_source == source_id and
                    (event.get("physical_dispatch_id") or event.get("event_id"))):
                record["dispatch_confirmed"] = True
                break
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
        source_id = record.get("source_observation_id")
        matching_events = []
        for event in execution_events:
            if not isinstance(event, Mapping):
                continue
            event_action_id = event.get("gca_action_id")
            event_source_id = event.get("pre_action_observation_id",
                event.get("source_observation_id"))
            if (expected_id is not None and event_action_id not in (None, "") and
                    str(event_action_id) == str(expected_id) and
                    (not source_id or event_source_id in (None, "") or
                        event_source_id == source_id)):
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
            record["execution_id"] = matched_event.get("execution_id")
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
        if execution_status in {"completed", "failed"}:
            record["status"] = execution_status
            record["execution_event"] = (dict(matched_event) if matched_event else {
                "gca_action_id": expected_id, "state": execution_status,
                "source": "aggregate_program_status"})
            record["execution_id"] = matched_event.get("execution_id") if matched_event else None
            record["execution_evidence_received"] = True
            record["accepted_action"] = dict(record.get("action") or {})
            if execution_status == "completed":
                completed_at_s = _execution_completion_time_s(matched_event, now_s)
                record["completed_at_s"] = completed_at_s
                if record.get("arm") is not None:
                    self.explorer.mark_execution_terminal(record["action_id"],
                        record["arm"], completed_at_s=completed_at_s)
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

    def _invalidate_gameplay_context(self, observation_id, timestamp_s):
        previous_score = self._last_score
        self._score_context_generation += 1
        self._last_score = None
        self._last_measurements = None
        self._last_measurement_source_timestamp_s = None
        if self.strategy is not None:
            self.strategy.frames.clear()
            self.strategy.last_frame_at = float("-inf")
            self.strategy.last_applied_request_id = None
            self.strategy.invalidate_context(self._score_context_generation)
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
                record.get("behaviour_outcome_credited")):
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
        if total_weight <= 0 or abs(weighted_signal) <= 1e-9:
            return False
        reward = .2 * weighted_signal / total_weight
        record["behaviour_outcome_credited"] = True
        self.explorer._credit_arm(record["arm"], reward, resolves_failure=False)
        self._emit_debug_event("gcav4.behaviour_action_feedback", {
            "state": "applied", "action_id": action_id,
            "native_action_arm": record["arm"], "reward": reward,
            "outcomes": associated_outcomes,
            "target_ids": list(dict.fromkeys(target_ids))})
        return True

    def _confirmed_actions_between(self, start_s, end_s):
        if (not isinstance(start_s, (int, float)) or
                not isinstance(end_s, (int, float)) or float(end_s) <= float(start_s)):
            return []
        return [record for record in self._action_history
            if record.get("status") == "completed" and record.get("action_id") and
            isinstance(record.get("accepted_action", record.get("action")), Mapping) and
            isinstance(record.get("arm"), tuple) and
            float(record.get("started_at_s", float("inf"))) < float(end_s)
            and isinstance(record.get("completed_at_s"), (int, float))
            and float(record["completed_at_s"]) > float(start_s)
            and float(record["completed_at_s"]) <= float(end_s)]

    def _ucb_scores(self):
        total = sum(self.explorer.execution_counts.values()) + 1.0
        scores = {}
        arms = [arm for arm in self.explorer.arms if arm != ("idle",)] or [("idle",)]
        for arm in arms:
            reward, updates = self.explorer.stats.get(arm, (0.0, 0.0))
            count = self.explorer.execution_counts.get(arm, 0.0)
            mean = reward / updates if updates else 1.0
            visual_total, visual_updates = self.explorer.visual_stats.get(arm, (0.0, 0.0))
            visual_mean = visual_total / visual_updates if visual_updates else 0.0
            visual_bonus = .15 * visual_mean / (
                self.explorer.visual_update_counts.get(arm, 0) + 1.0)
            scores[arm] = (mean + .9 * math.sqrt(math.log(total + 1) / (count + .5)) +
                visual_bonus)
        return scores or {("idle",): 1.0}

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

    @staticmethod
    def _normalized_scores(scores):
        if not scores:
            return {}
        values = list(scores.values())
        low, high = min(values), max(values)
        span = high - low
        return {arm: ((value - low) / span if span > 1e-9 else 0.0)
            for arm, value in scores.items()}

    def _selection_score_diagnostics(self, scores, behaviour_scores=None, *,
            weight=0.0, selection_pool=None, ucb_preferred=None,
            feasible_ucb_preferred=None,
            combined_preferred=None, final_selected=None, selection_override=None,
            proposals=None):
        pool = list(selection_pool if selection_pool is not None else scores)
        pool_ucb = {arm: scores[arm] for arm in pool if arm in scores}
        pool_behaviour = {arm: behaviour_scores[arm] for arm in pool
            if behaviour_scores is not None and arm in behaviour_scores}
        normalized_ucb = self._normalized_scores(pool_ucb)
        normalized_behaviour = self._normalized_scores(pool_behaviour)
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

    def behaviour_choice(self, scores):
        controller = self.behaviour
        baseline = max(scores, key=scores.get)
        if controller.strategy is None or controller.player is None:
            native = _arm_action(baseline, self.explorer, self._game_info, self._viewport)
            step = _action_step(native, self._viewport)
            kinds, targets = (), ()
            if controller.strategy is not None:
                step, kinds, targets = controller.unlocalized_action(step)
            diagnostics = self._selection_score_diagnostics(scores,
                selection_pool=list(scores), ucb_preferred=baseline,
                feasible_ucb_preferred=baseline,
                combined_preferred=baseline, final_selected=baseline,
                selection_override="none")
            return {"arm": baseline, "step": step, "kinds": kinds, "targets": targets,
                    "navigation": {"mode": "reactive", "keys": None, "route": ()},
                    "score_diagnostics": diagnostics}
        targets = controller.targets()
        steps = {arm: _arm_step(arm, self.explorer, self._game_info, self._viewport)
                 for arm in scores}
        behaviour_scores, proposals, confidence = {}, {}, 0.0
        blocked_arms = set()
        region_departure_arms = set()
        navigation_by_horizon = {}
        operation_timings = getattr(self, "_step3_operation_timings", None)
        for arm in scores:
            step = steps[arm]
            prediction_horizon = controller.expected_action_horizon(step)
            horizon_key = round(prediction_horizon, 3)
            if horizon_key not in navigation_by_horizon:
                spatial_started_at = (time.perf_counter()
                    if operation_timings is not None else None)
                navigation_by_horizon[horizon_key] = controller.navigation_decision(
                    targets, prediction_horizon)
                _record_operation_duration(operation_timings,
                    "spatial_analysis_ms", spatial_started_at)
            navigation = navigation_by_horizon[horizon_key]
            evaluation_started_at = (time.perf_counter()
                if operation_timings is not None else None)
            proposed, score, quality, kinds = controller.evaluate(step, targets,
                navigation=navigation, prediction_horizon=prediction_horizon)
            _record_operation_duration(operation_timings,
                "behaviour_evaluation_ms", evaluation_started_at)
            behaviour_scores[arm] = score
            # Only objects that affected this precise proposal can receive its
            # later outcome. Empty means the target association is uncertain.
            proposals[arm] = proposed, kinds, controller.last_evaluated_targets, navigation
            confidence = max(confidence, quality)
            if getattr(controller, "last_region_departure", False):
                region_departure_arms.add(arm)
            movement_keys = controller.movement_keys(proposed)
            if movement_keys and controller._edge_blocked(controller.player.point,
                    movement_keys):
                blocked_arms.add(arm)
        reliability = (sum(controller.reliability.values()) / len(controller.reliability)
                       if controller.reliability else 0.7)
        weight = self._guidance_weight * confidence * max(0.2, min(1.0, reliability))
        available = {arm: value for arm, value in scores.items() if arm not in blocked_arms}
        region_safe = {arm: value for arm, value in available.items()
            if arm not in region_departure_arms}
        selection_pool = region_safe or available or scores
        feasible_ucb_preferred = max(selection_pool, key=lambda arm: scores[arm])
        selected = combine_scores(selection_pool, behaviour_scores, weight)
        combined_preferred = selected
        navigation = (proposals[selected][3] if selected in proposals else {})
        route_keys = tuple(navigation.get("keys") or ())
        recovery_mode = navigation.get("mode") in {"astar", "frontier"}
        if recovery_mode and route_keys:
            route_arms = [arm for arm in selection_pool if
                controller.movement_keys(steps[arm]) == route_keys]
            if route_arms:
                # Recovery exists because reactive actions have failed or a
                # transition is blocked. Keep UCB arbitration over viable route
                # actions, but do not let unrelated exploration cancel the plan.
                selected = max(route_arms, key=lambda arm: scores.get(arm, float("-inf")))
        override = ("navigation_route" if selected != combined_preferred else
            "safety_filter" if feasible_ucb_preferred != baseline else "none")
        self._last_guidance_weight = weight
        controller.navigation_plan = proposals[selected][3]
        return {"arm": selected, "step": proposals[selected][0],
                "kinds": proposals[selected][1], "targets": proposals[selected][2],
                "navigation": proposals[selected][3],
                "score_diagnostics": self._selection_score_diagnostics(scores,
                    behaviour_scores, weight=weight, selection_pool=selection_pool,
                    ucb_preferred=baseline,
                    feasible_ucb_preferred=feasible_ucb_preferred,
                    combined_preferred=combined_preferred, final_selected=selected,
                    selection_override=override, proposals=proposals)}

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
        canonical_actions = []
        if action:
            if (action.get("action") == "mouse_move" and not action.get("keys") and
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
        canonical = canonical_actions[0] if len(canonical_actions) == 1 else None
        action_id = ((self._last_native_action.get("attempt_id")
            if isinstance(self._last_native_action, Mapping) else None)
            if canonical_actions else None)
        return type("V4Decision", (), {"controller_id": self.backend,
            "decision": Decision(plan=ActionPlan(actions=canonical_actions), note=note,
                provider_metadata={"agent_version": str(getattr(self, "agent_version",
                    self._config.get("gcav4_agent_version", "unknown"))), "source": note,
                    "gca_action_id": action_id,
                    "action_purpose": ("lifecycle" if note == "lifecycle_recovery"
                        else "gameplay"),
                    "lifecycle_state": self._lifecycle_state,
                    "gcav4_control_permissions": {
                        "gameplay_keys": sorted(getattr(self, "_gameplay_keys", ())),
                        "lifecycle_keys": sorted(set(getattr(self, "_lifecycle_keys", ())) |
                            set(getattr(self, "_start_keys", ())) |
                            set(getattr(self, "_restart_keys", ()))),
                        "allow_mouse": bool(getattr(self, "_allow_mouse", False))}})})()

    def _apply_strategic_measurements(self, parsed, source, observation):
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
        old_measurements = self._last_measurements or {}
        reported_score = parsed.get("score")
        reward = 0.0
        score_reward = 0.0
        indicator_rewards = {}
        score = reported_score
        if isinstance(score, (int, float)) and not isinstance(score, bool) and math.isfinite(float(score)):
            score = float(score)
            if old_score is not None:
                score_reward = max(-1.0, min(1.0,
                    (score - old_score) / max(1.0, abs(old_score), abs(score))))
                reward += score_reward
            self._last_score = score
        else:
            score = old_score
        prior_values = {str(row.get("name", "")).casefold(): row.get("value") for row in
            old_measurements.get("indicator_values", ()) if isinstance(row, Mapping)}
        semantics = {str(row["name"]).casefold(): row.get("reward_semantics", {}) for row in
            self._objective_indicators if isinstance(row, Mapping) and row.get("name")}
        indicator_values = {str(row.get("name", "")).casefold():
            {**dict(row), "name": str(row.get("name", "")).casefold()} for row in
            old_measurements.get("indicator_values", ()) if isinstance(row, Mapping) and row.get("name")}
        changes = {}
        indicator_intervals = {}
        attribution_intervals = []
        actions_by_indicator = {}
        action_count_by_indicator = {}
        normalized_measurements = {}
        for row in parsed.get("indicator_values", ()) or ():
            if isinstance(row, Mapping) and isinstance(row.get("name"), str):
                name = row["name"].casefold()
                normalized_measurements[name] = {
                    **normalized_measurements.get(name, {}), **dict(row), "name": name}
        for name, row in normalized_measurements.items():
            prior = prior_values.get(name)
            value = row.get("value")
            if value is None:
                value = prior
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
            prior_time = old_row.get("observed_at_s")
            declared_intervals = source.get("indicator_measurement_intervals") or {}
            declared_interval = next((value for key, value in declared_intervals.items()
                if str(key).casefold() == name), None)
            if (isinstance(row.get("value"), (int, float)) and
                    not isinstance(row.get("value"), bool) and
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
            if not isinstance(row.get("value"), (int, float)) or isinstance(row.get("value"), bool):
                continue
            direction = str(semantics.get(name, {}).get("direction", "increase"))
            delta = float(value) - float(prior)
            if direction == "decrease":
                delta = -delta
            elif direction == "maintain":
                delta = 0.0 if delta == 0 else -abs(delta)
            indicator_rewards[name] = max(-0.35, min(0.35,
                delta / max(1.0, abs(float(prior)), abs(float(value)))))
            reward += indicator_rewards[name]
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
        if score_reward and confirmed:
            share = score_reward / len(confirmed)
            for action in confirmed:
                self.explorer._credit_arm(action["arm"], share)
        # Indicator deltas use each indicator's own valid observation interval.
        # They remain creditable when the LLM omitted an unreadable score.
        for name, indicator_reward in indicator_rewards.items():
            indicator_interval = indicator_intervals.get(name)
            if indicator_interval:
                attribution_intervals.append(tuple(map(float, indicator_interval)))
            indicator_actions = (self._confirmed_actions_between(*indicator_interval)
                if indicator_interval else [])
            if indicator_reward and indicator_actions:
                share = indicator_reward / len(indicator_actions)
                for action in indicator_actions:
                    self.explorer._credit_arm(action["arm"], share)
        if failure_reward:
            # Failure feedback is associated with the request interval, not with
            # the presence of a score reading.
            failure_start = old_measurements.get("failure_assessed_at_s",
                old_measurements.get("measurement_source_timestamp_s"))
            failure_end = source.get("source_timestamp_s")
            if (isinstance(failure_start, (int, float)) and
                    isinstance(failure_end, (int, float))):
                attribution_intervals.append((float(failure_start), float(failure_end)))
            failure_actions = self._confirmed_actions_between(failure_start, failure_end)
            if failure_actions:
                share = failure_reward / len(failure_actions)
                for action in failure_actions:
                    self.explorer._credit_arm(action["arm"], share)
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
            else old_measurements.get("score_observed_at_s"))
        self._last_measurements = {"score": score,
            "score_observed_at_s": score_observed_at,
            "measurement_source_timestamp_s": source.get("source_timestamp_s"),
            "indicator_values": list(indicator_values.values()),
            "failure_observed_at_s": (source.get("source_timestamp_s")
                if new_failures else old_measurements.get("failure_observed_at_s")),
            "failure_assessed_at_s": (source.get("source_timestamp_s")
                if isinstance(source.get("source_timestamp_s"), (int, float)) and
                math.isfinite(float(source["source_timestamp_s"]))
                else old_measurements.get("failure_assessed_at_s")),
            "gameplay_failures": list(parsed.get("gameplay_failures", ()) or ())}
        resource_names = {str(row.get("name", "")).casefold() for row in self._objective_indicators
            if isinstance(row, Mapping) and row.get("kind") == "resource"}
        resource_changes = {name: delta for name, delta in changes.items()
            if name in resource_names}
        result = {**self._last_measurements, "reported_score": reported_score,
            "measurement_source_timestamp_s": source.get("source_timestamp_s"),
            "score_delta": (float(score) - float(old_score)
                if isinstance(score, (int, float)) and isinstance(old_score, (int, float)) else None),
            "indicator_changes": changes,
            "resource_indicator_changes": resource_changes,
            "measurement_interval_s": interval,
            "attributed_action_ids": [item["action_id"] for item in confirmed],
            "indicator_measurement_intervals": indicator_intervals,
            "attributed_action_ids_by_indicator": actions_by_indicator,
            "action_count_by_indicator": action_count_by_indicator,
            "reward": float(reward)}
        for start, end in set(attribution_intervals):
            for action_record in self._confirmed_actions_between(start, end):
                if float(action_record["completed_at_s"]) <= end:
                    action_record["measurement_processed"] = True
        self._evict_action_records()
        if parsed.get("gameplay_plan"):
            self._gameplay_plan = parsed["gameplay_plan"]
        return result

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
