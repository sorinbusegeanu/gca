"""GCA adapter for the official synchronous Kaggle GGA agent protocol."""

from __future__ import annotations

import atexit
import asyncio
import contextlib
import json
import logging
import math
import os
import re
import signal
import tempfile
import threading
import time
import uuid
from dataclasses import replace
from collections import deque
from concurrent.futures import (CancelledError as FutureCancelled, Future,
    ThreadPoolExecutor, TimeoutError as FutureTimeout)
from pathlib import Path
from typing import Any, Callable, Mapping

from agents.runtime_quantization import quantize_duration_frames
from catalog.games._base import GameDefinition, PlayerRole, RoleContext, RoleControls
from harnesses.actions import ActionContract, normalize_key
from harnesses.base import ActionOutcome, HarnessContext, HarnessObservation, ObservationFrame
from harnesses.cpu.adaptive_explorer import AdaptiveExplorer, ExplorerConfig
from harnesses.cpu.frames import CapturedFrame, VisualFrame, preprocess_frame
from harnesses.base import Decision
from tools.gga_runtime import OfficialGGARuntime, discover_official_gga_runtime


_PUBLIC_INFO_FIELDS = frozenset({
    "game_id", "title", "genre", "description", "controls", "remaining_s",
    "width", "height", "fps", "grid_frames", "watchdog_frames", "max_keys", "max_steps",
})
_RESTART_CODES = frozenset({"reload", "relaunch"})
_PHYSICAL_TOOLS = frozenset({"click", "move", "drag", "scroll", "press_key",
                              "hold_keys", "key_down", "key_up", "sequence"})
_HARNESS_CLEANUP_TIMEOUT_S = 30.0
_LUMINE_NATIVE_CHUNK_S = 0.2
_LUMINE_LATE_RESULT_WINDOW_S = 0.4
LOGGER = logging.getLogger(__name__)


class _AsyncLoop:
    """One long-lived asyncio loop for the synchronous GGA ``step`` interface."""

    def __init__(self) -> None:
        self.loop = asyncio.new_event_loop()
        self.thread = threading.Thread(target=self._run, name="gca-gga-agent-loop", daemon=True)
        self.thread.start()

    def _run(self) -> None:
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()
        pending = asyncio.all_tasks(self.loop)
        for task in pending:
            task.cancel()
        if pending:
            results = self.loop.run_until_complete(asyncio.gather(*pending, return_exceptions=True))
            for task, result in zip(pending, results):
                if isinstance(result, BaseException) and not isinstance(result, asyncio.CancelledError):
                    LOGGER.error("Background GCA task failed during loop shutdown (%s)",
                                 task.get_name(), exc_info=(type(result), result, result.__traceback__))
        self.loop.close()

    def submit(self, coroutine) -> Future:
        return asyncio.run_coroutine_threadsafe(coroutine, self.loop)

    def close(self) -> None:
        if self.loop.is_running():
            self.loop.call_soon_threadsafe(self.loop.stop)
        self.thread.join(timeout=2.0)


def _frame_image(image_bytes: bytes) -> tuple[int, int]:
    from PIL import Image
    from io import BytesIO
    with Image.open(BytesIO(image_bytes)) as image:
        image.verify()
        return image.size


def _hybrid_decision_trace(harness: Any, observation: HarnessObservation | None = None,
                           screenshot_ref: str | None = None) -> dict[str, Any]:
    """Return bounded arbitration and lifecycle evidence for the official trace."""
    source = getattr(harness, "last_trace", None)
    if not isinstance(source, dict):
        return {}
    fields = (
        "lifecycle", "execution_lifecycle_owner", "cpu_suppressed_by_lifecycle",
        "selected_execution_mode", "cpu_action", "selected_action",
        "selected_candidate_id", "visual_signatures_recognized",
        "arbitration_outcomes",
        "cpu_candidate_scores", "cpu_counterfactual_candidate_id", "current_objective",
        "current_objective_id", "guidance", "guidance_effect", "action_effects",
        "internal_reward_updates", "objective_reward_events", "tactical_recommendation",
        "action_program",
    )
    result = {key: source[key] for key in fields if key in source}
    if "lifecycle" not in result and source.get("gcav4_lifecycle_state"):
        result["lifecycle"] = {"state": source["gcav4_lifecycle_state"]}
    if observation is not None:
        result.update(decision_source_observation_id=getattr(observation, "observation_id", None),
            source_frame_id=getattr(observation, "frame_number", getattr(observation, "frame", None)),
            source_screenshot_ref=screenshot_ref,
            screenshot_available=bool(getattr(observation, "screenshot_path", None) or
                getattr(observation, "image_bytes", None) or getattr(observation, "image", None)))
    return result


def _confirmed_pointer(held_state: Mapping[str, Any] | None,
                       execution: Mapping[str, Any]) -> list[float] | None:
    raw = (held_state or {}).get("pointer")
    if isinstance(raw, Mapping):
        raw = [raw.get("x"), raw.get("y")]
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        return None
    try:
        x, y = float(raw[0]), float(raw[1])
    except (TypeError, ValueError):
        return None
    if max(abs(x), abs(y)) > 1.0:
        x /= max(1.0, float(execution.get("viewport_width") or 1280))
        y /= max(1.0, float(execution.get("viewport_height") or 720))
    return [x, y]


def _confirmed_wheel(dispatch: Sequence[Mapping[str, Any]]) -> int:
    total = 0
    for item in dispatch:
        if item.get("event") != "wheel":
            continue
        try:
            total += -int(item.get("delta_y", item.get("deltaY", 0)) or 0)
        except (TypeError, ValueError):
            continue
    return total


def _write_frame(root: Path, episode_id: str, frame_number: int, data: bytes) -> Path:
    episode_dir = root / re.sub(r"[^A-Za-z0-9_.-]+", "_", episode_id)
    episode_dir.mkdir(parents=True, exist_ok=True)
    target = episode_dir / f"{frame_number:09d}.jpg"
    if not target.is_file():
        temporary = target.with_suffix(".jpg.tmp")
        temporary.write_bytes(data)
        temporary.replace(target)
    return target


def _persist_screenshot(target: Path, data: bytes, queued_at: float) -> dict[str, Any]:
    """Persist one exact source frame off the inference path and report its timing."""
    started = time.perf_counter()
    target.parent.mkdir(parents=True, exist_ok=True)
    already_present = target.is_file()
    if not already_present:
        temporary = target.with_name(f".{target.name}.{uuid.uuid4().hex}.tmp")
        try:
            temporary.write_bytes(data)
            os.replace(temporary, target)
        finally:
            with contextlib.suppress(OSError):
                temporary.unlink()
    completed = time.perf_counter()
    import hashlib
    return {
        "queue_delay_s": max(0.0, started - queued_at),
        "write_latency_s": max(0.0, completed - started),
        "persistence_latency_s": max(0.0, completed - queued_at),
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "already_present": already_present,
    }


def observation_to_harness(
    observation: Any,
    *,
    runtime: OfficialGGARuntime,
    episode_id: str,
    screenshot_root: Path,
    scene_id: str = "episode:0",
    last_execution: Mapping[str, Any] | None = None,
    standalone_lumine: bool = False,
    gamescaling_mode: bool = False,
    cpu_visual_monitoring: bool = False,
    observation_index: int | None = None,
    execution_history: tuple[dict[str, Any], ...] = (),
) -> HarnessObservation:
    """Convert an actual GGA API 1.3 Observation without evaluator-side fields."""
    conversion_started = time.perf_counter()
    info = dict(getattr(observation, "info", {}) or {})
    image = bytes(getattr(observation, "image"))
    if standalone_lumine:
        from io import BytesIO
        from PIL import Image
        with Image.open(BytesIO(image)) as frame:
            width, height = frame.size
            if frame.format != "JPEG":
                raise ValueError(f"GGA observation image must be JPEG, got {frame.format!r}")
    else:
        width, height = _frame_image(image)
    info_width, info_height = info.get("width"), info.get("height")
    if (isinstance(info_width, int) and isinstance(info_height, int)
            and (info_width, info_height) != (width, height)):
        raise ValueError(
            f"GGA observation image is {width}x{height}; public viewport says "
            f"{info_width}x{info_height}"
        )
    width, height = int(info_width or width), int(info_height or height)
    elapsed_s = float(getattr(observation, "elapsed_s", 0.0))
    frame_number = getattr(observation, "frame", None)
    if not isinstance(frame_number, int):
        frame_number = round(elapsed_s * float(info.get("fps") or 20))
    received_at = time.monotonic()
    retain_cpu_frame = not standalone_lumine or cpu_visual_monitoring
    frame_path = _write_frame(screenshot_root, episode_id, frame_number, image) \
        if retain_cpu_frame else None
    visual_frame = preprocess_frame(CapturedFrame(
            frame_id=frame_number,
            episode_id=episode_id,
            captured_at_monotonic_s=received_at,
            received_at_monotonic_s=received_at,
            compressed_rgb=image,
            source_format="jpeg",
            source="official_gga_observation",
        ), timestamp_uncertain=True) if retain_cpu_frame else None

    raw_frames = (() if standalone_lumine else
                  list(getattr(observation, "history", ()) or ()) +
                  list(getattr(observation, "frames", ()) or ()))
    distinct: dict[int, tuple[float, bytes]] = {}
    for frame_t, frame_bytes in raw_frames:
        frame_t = float(frame_t)
        number = round(frame_t * float(info.get("fps") or 20))
        distinct[number] = (frame_t, bytes(frame_bytes))
    # The protocol guarantees `image` is the current decision frame. Make it
    # authoritative if a rounded history timestamp collides with its frame.
    distinct[frame_number] = (elapsed_s, image)
    frames: list[ObservationFrame] = []
    if retain_cpu_frame:
        for number, (frame_t, frame_bytes) in sorted(distinct.items())[-8:]:
            path = frame_path if number == frame_number else _write_frame(
                screenshot_root, episode_id, number, frame_bytes)
            frames.append(ObservationFrame(
                t=frame_t,
                screenshot_path=path,
                captured_at_monotonic_s=received_at,
                frame_number=number,
                capture_completed_monotonic_s=received_at,
                capture_timestamp_uncertain=True,
            ))

    public_info = {key: info[key] for key in _PUBLIC_INFO_FIELDS if key in info}
    public_info["width"], public_info["height"] = width, height
    held_state = dict(getattr(observation, "held", {}) or {})
    program_left_s = float(getattr(observation, "program_left_s", 0.0) or 0.0)
    raw_last_action = dict(getattr(observation, "last_action", {}) or {})
    outcome = _action_outcome(raw_last_action, last_execution, received_at,
        program_left_s=program_left_s, fps=float(info.get("fps") or 20),
        frame=frame_number, program=getattr(observation, "program", ()), held_state=held_state)
    capture_elapsed = getattr(observation, "image_captured_elapsed_s", None)
    if not isinstance(capture_elapsed, (int, float)):
        capture_times = [float(frame_t) for frame_t, _ in
                         (getattr(observation, "frames", ()) or ())]
        capture_elapsed = max(capture_times) if capture_times else None
    source_frame_age_s = (max(0.0, elapsed_s - float(capture_elapsed))
                          if capture_elapsed is not None else None)
    browser_capture_latency_s = getattr(observation, "browser_capture_latency_s", None)
    return HarnessObservation(
        step_index=frame_number,
        t=elapsed_s,
        screenshot_path=frame_path,
        previous_result=raw_last_action,
        remaining_s=(float(info["remaining_s"]) if info.get("remaining_s") is not None else None),
        frame_history=tuple((frame.t, frame.screenshot_path) for frame in frames[:-1]),
        public_info=public_info,
        held_state=held_state,
        program_left_s=program_left_s,
        last_action=(dict(last_execution.get("canonical_action") or {})
                     if last_execution else None),
        frame_number=frame_number,
        episode_id=episode_id,
        observation_id=f"{episode_id}:{frame_number}",
        captured_at_monotonic_s=received_at,
        capture_completed_monotonic_s=received_at,
        capture_timestamp_uncertain=True,
        recent_observations=tuple(frames),
        action_outcome=outcome,
        scene_id=scene_id,
        screenshot_archive_path=frame_path,
        visual_frame=visual_frame,
        image_bytes=image if (standalone_lumine or gamescaling_mode) else None,
        runtime_timings={
            "adapter_observation_materialization_s": time.perf_counter() - conversion_started,
            **({"browser_capture_latency_s": float(browser_capture_latency_s)}
               if isinstance(browser_capture_latency_s, (int, float))
               and browser_capture_latency_s >= 0 else {}),
            **({"browser_frame_age_s": source_frame_age_s}
               if source_frame_age_s is not None else {}),
        },
        observation_index=observation_index,
        execution_history=execution_history,
    )


def _action_has_pointer_motion(action: Mapping[str, Any]) -> bool:
    if action.get("action") in {"mouse_move", "move"}:
        return True
    if action.get("action") not in {"lumine_chunk", "gamescaling_chunk"}:
        return False
    return any(isinstance(step, Mapping) and
        isinstance(step.get("x"), (int, float)) and isinstance(step.get("y"), (int, float))
        for step in action.get("steps", ()))


def _physical_input_events(actions: tuple[dict[str, Any], ...], execution: Mapping[str, Any],
                           last_action: Mapping[str, Any], observed_at: float,
                           *, fps: float, frame: int | None,
                           program: Any = ()) -> list[dict[str, Any]]:
    """Reconstruct confirmed input edges from accepted GGA actions/program state."""
    execution_id = str(execution.get("execution_id") or "")
    if not execution_id:
        return []
    rows: list[tuple[int, str, dict[str, Any]]] = []
    input_state = execution.get("input_event_state")
    if not isinstance(input_state, dict):
        input_state = {"confirmed": set(), "pending": {}}
        if isinstance(execution, dict):
            execution["input_event_state"] = input_state
    active_program = [item for item in (program or ()) if isinstance(item, Mapping)]
    is_sequence = execution.get("tool") == "sequence" or bool(execution.get("program_owner"))
    sequence_execution_id = input_state.get("canonical_sequence_execution_id")
    canonical_slices: list[dict[str, Any]] = []
    if is_sequence and sequence_execution_id != execution_id:
        # Build a single canonical timeline for the native program. Runtime
        # `program` entries describe slices currently executing, not a new
        # sequence origin; using each slice start as an origin duplicated and
        # shifted later edges on every continuation.
        start_frame = execution.get("started_frame")
        if not isinstance(start_frame, (int, float)):
            start_frame = last_action.get("frame")
        try:
            start_frame = float(start_frame) if isinstance(start_frame, (int, float)) else None
        except (TypeError, ValueError, OverflowError):
            start_frame = None
        if start_frame is not None:
            elapsed_ms = 0.0
            for action_index, action in enumerate(actions):
                kind = str(action.get("action") or "")
                if kind in {"lumine_chunk", "gamescaling_chunk"}:
                    source_steps = [step for step in action.get("steps", ())
                        if isinstance(step, Mapping)]
                else:
                    point = _pixel_coordinates(action,
                        int(execution.get("viewport_width", 1280)),
                        int(execution.get("viewport_height", 720)))
                    step = {"keys": _action_keys(action), "buttons": _action_buttons(action),
                        "wheel": int(action.get("wheel", 0) or 0),
                        "duration_ms": _duration_ms(action,
                            default=50 if kind in {"click", "press_key"} else 200)}
                    if "x" in point and "y" in point:
                        step.update(x=point["x"], y=point["y"])
                    source_steps = [step]
                for action_slice_index, source_step in enumerate(source_steps):
                    step = dict(source_step)
                    keys = sorted(str(value) for value in step.get("keys", ()) or ())
                    buttons = sorted(str(value) for value in step.get("buttons", ()) or ())
                    point = (step.get("x"), step.get("y"))
                    offset_frames = quantize_duration_frames(elapsed_ms, fps)
                    canonical_slices.append({**step, "keys": keys, "buttons": buttons,
                        "wheel": int(step.get("wheel", 0) or 0),
                        "duration_ms": max(0, int(step.get("duration_ms", 0) or 0)),
                        "canonical_action_index": action_index,
                        "canonical_action_slice_index": action_slice_index,
                        "canonical_slice_index": len(canonical_slices),
                        "scheduled_start_frame": start_frame + offset_frames})
                    elapsed_ms += max(0, int(step.get("duration_ms", 0) or 0))
            if canonical_slices:
                combined = {"action": "gamescaling_chunk", "steps": canonical_slices,
                    "start_frame": start_frame}
                rows.append((0, "canonical_sequence", combined))
                input_state["canonical_sequence_execution_id"] = execution_id
                input_state["canonical_slices"] = canonical_slices
    if is_sequence and input_state.get("canonical_sequence_execution_id") == execution_id:
        # Associate each runtime-reported slice with its canonical slice on every
        # observation. This is evidence only: it never resets canonical timing.
        canonical_slices = input_state.get("canonical_slices", canonical_slices)
        correlations = input_state.setdefault("runtime_slice_correlations", {})
        for runtime_index, runtime_slice in enumerate(active_program):
            runtime_start = runtime_slice.get("start_frame")
            if not isinstance(runtime_start, (int, float)):
                continue
            runtime_keys = sorted(str(value) for value in runtime_slice.get("keys", ()) or ())
            runtime_buttons = sorted(str(value) for value in runtime_slice.get("buttons", ()) or ())
            match = next((item for item in canonical_slices
                if int(item["scheduled_start_frame"]) == int(runtime_start)
                and item["keys"] == runtime_keys and item["buttons"] == runtime_buttons), None)
            if match is not None:
                correlation_id = f"{int(runtime_start)}:{runtime_index}"
                correlations[correlation_id] = {
                    "runtime_start_frame": int(runtime_start),
                    "canonical_action_index": match["canonical_action_index"],
                    "canonical_action_slice_index": match["canonical_action_slice_index"],
                    "canonical_slice_index": match["canonical_slice_index"],
                }
    # GGA confirms direct tool replies with last_action.ok. For short input edges
    # that have already been released by the next screenshot, the accepted tool
    # and its effective frame still provide authoritative dispatch evidence.
    if (not rows and not is_sequence and execution.get("tool") != "skip" and
            not execution.get("continued_program")):
        for index, action in enumerate(actions):
            if (_action_keys(action) or _action_buttons(action) or
                    _action_has_pointer_motion(action) or
                    action.get("action") in {"lumine_chunk", "gamescaling_chunk"} and
                    any(int(step.get("wheel", 0)) for step in action.get("steps", ()))):
                rows.append((index, "accepted_action", dict(action)))
                if execution.get("tool") == "sequence":
                    break
    result: list[dict[str, Any]] = []
    input_index = 0
    for action_index, source, action in rows:
        start_frame = action.get("start_frame", last_action.get("frame"))
        try:
            dispatch_time = (observed_at - max(0.0, int(frame) - int(start_frame)) / max(1.0, fps)
                if frame is not None and start_frame is not None else
                float(execution.get("submitted_at_monotonic_s") or observed_at))
            dispatch_game_time = float(start_frame) / max(1.0, fps) if start_frame is not None else None
        except (TypeError, ValueError, OverflowError):
            dispatch_time, dispatch_game_time = observed_at, None
        # Official GGA supplies the exact episode frame where an accepted
        # action took effect (`last_action.frame`) and sequence start frames.
        # The host-monotonic value is reconstructed from that authoritative
        # frame, so retain the frame-clock provenance for downstream causal
        # attribution instead of marking every accepted action uncertain.
        dispatch_time_uncertain = dispatch_game_time is None
        if action.get("action") in {"lumine_chunk", "gamescaling_chunk"}:
            steps = [step for step in action.get("steps", ()) if isinstance(step, Mapping)]
            if execution.get("tool") == "scroll":
                wheel = sum(int(step.get("wheel", 0) or 0) for step in steps)
                if wheel:
                    x, y = action.get("mouse_endpoint", (0, 0))
                    event = {"event": "wheel", "delta_x": 0, "delta_y": -wheel,
                             "client_x": x, "client_y": y}
                    result.append({**_dispatch_provenance(event, action, execution,
                        action_index, input_index, dispatch_time, dispatch_game_time, source),
                        "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                    input_index += 1
                continue
            if execution.get("tool") == "sequence":
                previous_keys: set[str] = set()
                previous_buttons: set[str] = set()
                previous_point = None
                elapsed_slice_ms = 0.0
                for slice_index, step in enumerate(steps):
                    keys = {str(key) for key in step.get("keys", ()) or ()}
                    buttons = {str(button) for button in step.get("buttons", ()) or ()}
                    point = (step.get("x"), step.get("y"))
                    step_action = {**dict(action), "slice_index": slice_index,
                        "keys": sorted(keys), "buttons": sorted(buttons),
                        "x": point[0], "y": point[1],
                        "wheel": int(step.get("wheel", 0) or 0),
                        "canonical_action_index": int(step.get("canonical_action_index", 0)),
                        "canonical_action_slice_index": int(step.get(
                            "canonical_action_slice_index", slice_index)),
                        "canonical_slice_index": int(step.get("canonical_slice_index", slice_index))}
                    elapsed_slice_frames = quantize_duration_frames(elapsed_slice_ms, fps)
                    elapsed_slice_s = elapsed_slice_frames / max(1.0, fps)
                    slice_time = dispatch_time + elapsed_slice_s
                    slice_game_time = (dispatch_game_time + elapsed_slice_s
                                       if dispatch_game_time is not None else None)
                    for key in sorted(previous_keys - keys):
                        result.append({**_dispatch_provenance(
                            {"event": "keyup", "key": key}, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    for button in sorted(previous_buttons - buttons):
                        result.append({**_dispatch_provenance(
                            {"event": "mouseup", "button": button}, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    for key in sorted(keys - previous_keys):
                        result.append({**_dispatch_provenance(
                            {"event": "keydown", "key": key}, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    for button in sorted(buttons - previous_buttons):
                        event = {"event": "mousedown", "button": button}
                        if all(isinstance(value, (int, float)) for value in point):
                            event.update(client_x=int(point[0]), client_y=int(point[1]))
                        result.append({**_dispatch_provenance(event, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    if (all(isinstance(value, (int, float)) for value in point) and
                            point != previous_point):
                        event = {"event": "mousemove", "client_x": int(point[0]),
                                 "client_y": int(point[1])}
                        result.append({**_dispatch_provenance(event, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    wheel = int(step.get("wheel", 0) or 0)
                    if wheel:
                        event = {"event": "wheel", "delta_x": 0, "delta_y": -wheel}
                        if all(isinstance(value, (int, float)) for value in point):
                            event.update(client_x=int(point[0]), client_y=int(point[1]))
                        result.append({**_dispatch_provenance(event, step_action, execution,
                            action_index, input_index, slice_time, slice_game_time, source),
                            "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
                        input_index += 1
                    previous_keys, previous_buttons = keys, buttons
                    previous_point = point
                    elapsed_slice_ms += max(0, int(step.get("duration_ms", 33) or 0))
                continue
        for key in _action_keys(action):
            event = {"event": "keydown", "key": key}
            result.append({**_dispatch_provenance(event, action, execution,
                action_index, input_index, dispatch_time, dispatch_game_time, source),
                "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
            input_index += 1
        for button in _action_buttons(action):
            event = {"event": "mousedown", "button": button}
            coords = _pixel_coordinates(action, int(execution.get("viewport_width", 1280)),
                                        int(execution.get("viewport_height", 720)))
            if "x" in coords and "y" in coords:
                event.update(client_x=coords["x"], client_y=coords["y"])
            result.append({**_dispatch_provenance(event, action, execution,
                action_index, input_index, dispatch_time, dispatch_game_time, source),
                "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
            input_index += 1
        if action.get("action") in {"mouse_move", "move"}:
            coords = _pixel_coordinates(action, int(execution.get("viewport_width", 1280)),
                                        int(execution.get("viewport_height", 720)))
            result.append({**_dispatch_provenance({"event": "mousemove", **{
                    "client_x": coords.get("x", 0), "client_y": coords.get("y", 0)}},
                action, execution, action_index, input_index, dispatch_time,
                dispatch_game_time, source),
                "input_dispatch_timestamp_uncertain": dispatch_time_uncertain})
            input_index += 1
        if source == "program_state":
            confirmed = execution.setdefault("confirmed_action_indexes", set())
            if isinstance(confirmed, set):
                confirmed.add(action_index)
    # A native sequence may contain future input edges that have not reached the
    # runtime yet. Keep them with the execution and publish each edge only after
    # the runtime frame confirms it. Continuations share this state by reference.
    state = execution.get("input_event_state")
    if not isinstance(state, dict):
        state = {"confirmed": set(), "pending": {}}
        if isinstance(execution, dict):
            execution["input_event_state"] = state
    confirmed = state.setdefault("confirmed", set())
    pending = state.setdefault("pending", {})
    if not isinstance(confirmed, set) or not isinstance(pending, dict):
        return result
    cutoff = execution.get("input_confirmation_frame", frame)
    if cutoff is None:
        cutoff = last_action.get("frame")
    cutoff = float(cutoff) if isinstance(cutoff, (int, float)) else None
    discard_future = bool(execution.get("discard_unexecuted_input_events"))
    by_id = {str(row.get("physical_dispatch_id")): row for row in pending.values()
        if isinstance(row, Mapping) and row.get("physical_dispatch_id")}
    by_id.update({str(row.get("physical_dispatch_id")): row for row in result
        if row.get("physical_dispatch_id")})
    emitted: list[dict[str, Any]] = []
    for event_id, row in by_id.items():
        if event_id in confirmed:
            pending.pop(event_id, None)
            continue
        event_frame = row.get("input_dispatch_frame")
        if cutoff is not None and isinstance(event_frame, (int, float)) and event_frame <= cutoff:
            emitted.append(dict(row))
            confirmed.add(event_id)
            pending.pop(event_id, None)
        elif not discard_future:
            pending[event_id] = dict(row)
        else:
            pending.pop(event_id, None)
    return emitted


def _action_keys(action: Mapping[str, Any]) -> list[str]:
    kind = str(action.get("action") or "")
    if kind in {"lumine_chunk", "gamescaling_chunk"}:
        return [str(key) for step in action.get("steps", ())
                for key in (step.get("keys", ()) if isinstance(step, Mapping) else ())]
    if kind in {"press_key", "key_down"}:
        return [str(action.get("key"))] if action.get("key") else []
    if kind in {"press_keys", "set_keys", "hold_keys"}:
        raw = action.get("keys", ())
        return [raw] if isinstance(raw, str) else [str(key) for key in raw]
    return [str(key) for key in action.get("keys", ())] if isinstance(action.get("keys"), (list, tuple)) else []


def _action_buttons(action: Mapping[str, Any]) -> list[str]:
    kind = str(action.get("action") or "")
    if kind in {"lumine_chunk", "gamescaling_chunk"}:
        return [str(button) for step in action.get("steps", ())
                for button in (step.get("buttons", ()) if isinstance(step, Mapping) else ())]
    if kind in {"click", "click_hold", "drag"}:
        return [str(action.get("button") or "left")]
    buttons = action.get("buttons", ())
    return [buttons] if isinstance(buttons, str) else [str(button) for button in buttons]


def _validate_v4_action_permissions(actions: Sequence[Mapping[str, Any]],
                                    provider_metadata: Mapping[str, Any] | None) -> None:
    """Fail closed at dispatch for a V4 decision carrying runtime permissions."""
    metadata = provider_metadata if isinstance(provider_metadata, Mapping) else {}
    permissions = metadata.get("gcav4_control_permissions")
    if not isinstance(permissions, Mapping):
        return
    gameplay_keys = {str(key).casefold() for key in permissions.get("gameplay_keys", ())}
    lifecycle_keys = {str(key).casefold() for key in permissions.get("lifecycle_keys", ())}
    purpose = str(metadata.get("action_purpose") or "gameplay").casefold()
    allowed_keys = gameplay_keys | (lifecycle_keys if purpose == "lifecycle" else set())
    for action in actions:
        if not isinstance(action, Mapping):
            continue
        invalid_keys = sorted({key for key in _action_keys(action)
            if key.casefold() not in allowed_keys})
        if invalid_keys:
            raise ValueError(
                f"V4 keyboard controls {invalid_keys!r} are not permitted for {purpose}")
        kind = str(action.get("action") or "")
        buttons = _action_buttons(action)
        uses_mouse = bool(buttons or _action_has_pointer_motion(action) or
            kind in {"click", "click_hold", "drag", "mouse_move", "move", "scroll"} or
            int(action.get("wheel", 0) or 0))
        if kind in {"lumine_chunk", "gamescaling_chunk"}:
            uses_mouse = uses_mouse or any(
                isinstance(step, Mapping) and int(step.get("wheel", 0) or 0)
                for step in action.get("steps", ()))
        if uses_mouse and not bool(permissions.get("allow_mouse", False)):
            raise ValueError("V4 mouse input is not permitted by runtime controls")
        allowed_buttons = permissions.get("mouse_buttons")
        if allowed_buttons is not None and set(buttons).difference(allowed_buttons):
            raise ValueError("V4 mouse controls are not permitted by runtime controls")


def _dispatch_provenance(event: dict[str, Any], action: Mapping[str, Any],
                         execution: Mapping[str, Any], action_index: int, input_index: int,
                         dispatch_time: float, game_time: float | None, source: str) -> dict[str, Any]:
    execution_id = str(execution.get("execution_id") or "")
    physical_id = f"{execution_id}:{action_index}:{input_index}"
    result = {**event, "event_id": physical_id, "physical_dispatch_id": physical_id,
        "execution_id": execution_id, "parent_execution_id": execution.get("parent_execution_id"),
        "script_execution_id": execution.get("script_execution_id"),
        "script_step_index": execution.get("script_step_index"),
        "script_id": execution.get("script_id"),
        "request_id":execution.get("request_id"), "proposal_id":execution.get("proposal_id"),
        "gca_action_id": execution.get("gca_action_id"),
        "controller_id": execution.get("controller_id"), "candidate_id": execution.get("candidate_id"),
        "action_purpose": execution.get("action_purpose"),
        "lifecycle_state": execution.get("lifecycle_state"),
        "candidate_trial_id": execution.get("candidate_trial_id"), "trial_id": execution.get("candidate_trial_id"),
        "context_key": execution.get("candidate_context_key"),
        "source_observation_id": execution.get("observation_id"),
        "proposal_source_observation_id":execution.get("proposal_source_observation_id"),
        "proposal_source_capture_monotonic_s":execution.get(
            "proposal_source_capture_monotonic_s"),
        "inference_started_monotonic_s":execution.get("inference_started_monotonic_s"),
        "inference_completed_monotonic_s":execution.get("inference_completed_monotonic_s"),
        "arbitration_observation_id":execution.get("arbitration_observation_id"),
        "arbitration_monotonic_s":execution.get("arbitration_monotonic_s"),
        "pre_action_observation_id": execution.get("observation_id"),
        "source_scene_id": execution.get("scene_id"), "action_index": action_index,
        "intended_effect": execution.get("intended_effect"),
        "component_influence": dict(execution.get("component_influence", {}))
            if isinstance(execution.get("component_influence"), Mapping) else {},
        # Browser client coordinates are pixels even when the requested action
        # used normalized coordinates. Preserve that request on nested action.
        "action": dict(action), "coordinate_space": "pixels",
        "input_dispatch_monotonic_s": dispatch_time, "input_dispatch_game_time_s": game_time,
        "input_dispatch_frame": (round(float(game_time) * float(execution.get("fps", 20.0)))
            if game_time is not None else None),
        "input_dispatch_timestamp_source": source,
        "input_dispatch_confirmed_at_monotonic_s": execution.get("confirmed_at_monotonic_s")}
    if "slice_index" in action:
        state = {"keys": list(action.get("keys", ())),
            "buttons": list(action.get("buttons", ())),
            "wheel": int(action.get("wheel", 0) or 0)}
        if isinstance(action.get("x"), (int, float)) and isinstance(action.get("y"), (int, float)):
            state["x"], state["y"] = int(action["x"]), int(action["y"])
        result["physical_input_state"] = state
    return result


def _canonical_execution_duration_ms(actions: tuple[dict[str, Any], ...],
                                    execution: Mapping[str, Any], *,
                                    fps: float = 20.0) -> float | None:
    rate = float(execution.get("fps") or fps or 20.0)
    expected_frames = execution.get("expected_duration_frames")
    if isinstance(expected_frames, (int, float)):
        return max(0.0, float(expected_frames)) * 1000.0 / rate
    expected_s = execution.get("expected_duration_s")
    if isinstance(expected_s, (int, float)) and math.isfinite(float(expected_s)):
        frames = quantize_duration_frames(max(0.0, float(expected_s) * 1000.0), rate)
        return frames * 1000.0 / rate
    total_ms = 0.0
    for action in actions:
        kind = str(action.get("action") or "")
        if kind in {"gamescaling_chunk", "lumine_chunk"}:
            steps = action.get("steps", ())
            if not isinstance(steps, (tuple, list)):
                return None
            total_ms += sum(max(0.0, float(step.get("duration_ms", 0) or 0))
                for step in steps if isinstance(step, Mapping))
        else:
            default = 50 if kind in {"click", "press_key"} else 200
            total_ms += _duration_ms(action, default=default)
    if not actions:
        return None
    frames = quantize_duration_frames(total_ms, rate)
    return frames * 1000.0 / rate


def _confirmed_execution_timing(execution: Mapping[str, Any],
                                actions: tuple[dict[str, Any], ...], observed_at: float,
                                *, fps: float, frame: int | None
                                ) -> dict[str, Any]:
    """Copy runtime-confirmed timing without deriving completion from a schedule."""
    start_frame = execution.get("started_frame")
    end_frame = execution.get("terminated_frame", execution.get("completed_frame"))
    if not isinstance(start_frame, (int, float)):
        start_frame = None
    if not isinstance(end_frame, (int, float)):
        end_frame = None
    duration_ms = _canonical_execution_duration_ms(actions, execution, fps=fps)
    start_time = execution.get("started_at_monotonic_s")
    end_time = execution.get("terminated_at_monotonic_s")
    if not isinstance(start_time, (int, float)):
        start_time = None
    if not isinstance(end_time, (int, float)):
        end_time = None
    termination_source = execution.get("termination_timing_source")
    if (end_time is None and end_frame is not None and
            isinstance(frame, (int, float)) and float(frame) >= float(end_frame) and
            termination_source == "runtime_program_horizon_confirmed"):
        # The runtime confirms completion at this exact episode frame but may
        # only report it on a later screenshot. Anchor host-monotonic time to
        # that observation and the known frame interval instead of treating the
        # later feedback-observation time as the physical completion time.
        end_time = float(observed_at) - (float(frame) - float(end_frame)) / max(1.0, fps)
    return {"started_frame": int(start_frame) if start_frame is not None else None,
        "start_frame_confirmed": bool(execution.get("start_frame_confirmed")),
        "start_frame_timing_source": execution.get("start_frame_timing_source"),
        "terminated_frame": int(end_frame) if end_frame is not None else None,
        "started_at_monotonic_s": float(start_time) if start_time is not None else None,
        "terminated_at_monotonic_s": float(end_time) if end_time is not None else None,
        "expected_duration_ms": duration_ms,
        "termination_timing_source": termination_source}


def _action_outcome(last_action: dict[str, Any], execution: Mapping[str, Any] | None,
                    observed_at: float, *, program_left_s: float = 0.0,
                    fps: float = 20.0, frame: int | None = None,
                    program: Any = (), held_state: Mapping[str, Any] | None = None) -> ActionOutcome | None:
    if not execution:
        return None
    accepted = bool(last_action.get("ok")) and not last_action.get("notice")
    tool = str(execution.get("tool") or "skip")
    canonical = execution.get("canonical_action")
    raw_actions = execution.get("canonical_actions")
    if isinstance(raw_actions, (tuple, list)):
        actions = tuple(dict(item) for item in raw_actions if isinstance(item, Mapping))
    else:
        actions = (dict(canonical),) if isinstance(canonical, Mapping) else ()
    errors = () if accepted else (str(last_action.get("error") or last_action.get("notice") or
                                      "official GGA runtime declined or skipped the action"),)
    execution_id = str(execution.get("execution_id") or "")
    timing = _confirmed_execution_timing(execution, actions, observed_at,
        fps=fps, frame=frame)
    dispatch = (_physical_input_events(actions, execution, last_action, observed_at,
        fps=fps, frame=frame, program=program) if accepted and
        (tool in _PHYSICAL_TOOLS or execution.get("program_owner")) else [])
    execution_events = []
    continuation_skip = tool == "skip" and bool(execution.get("continued_program"))
    program_state = ("interrupted" if last_action.get("replaced") or last_action.get("dropped") else
                     "failed" if not accepted else
                     "running" if continuation_skip and program_left_s > 0 else
                     "completed" if continuation_skip else
                     "completed" if program_left_s <= 0 else "running")
    if execution.get("program_owner"):
        execution_events.append({
            "execution_id": execution_id,
            "gca_action_id": execution.get("gca_action_id"),
            "script_execution_id": execution.get("script_execution_id"),
            "script_step_index": execution.get("script_step_index"),
            "script_id": execution.get("script_id"),
            "request_id": execution.get("request_id"), "proposal_id": execution.get("proposal_id"),
            "controller_id": execution.get("controller_id"),
            "state": program_state,
            "started_at_monotonic_s": timing["started_at_monotonic_s"],
            "started_frame": timing["started_frame"],
            "start_frame_confirmed": timing["start_frame_confirmed"],
            "start_frame_timing_source": timing["start_frame_timing_source"],
            "observed_frame": frame,
            "observed_at_monotonic_s": observed_at,
            "terminated_at_monotonic_s": (timing["terminated_at_monotonic_s"]
                if program_state == "completed" else None),
            "completed_at_monotonic_s": (timing["terminated_at_monotonic_s"]
                if program_state == "completed" else None),
            "terminated_frame": (timing["terminated_frame"]
                if program_state == "completed" else None),
            "termination_timing_source": (timing["termination_timing_source"]
                if program_state == "completed" else None),
            "frame_duration_ms": 1000.0 / max(1.0, fps),
            "candidate_id": execution.get("candidate_id"),
            "candidate_trial_id": execution.get("candidate_trial_id"),
            "pre_action_observation_id": execution.get("observation_id"),
            "intended_effect": execution.get("intended_effect"),
            "component_influence": dict(execution.get("component_influence", {}))
                if isinstance(execution.get("component_influence"), Mapping) else {},
            "context_key": execution.get("candidate_context_key"),
            "actual_input": bool(dispatch),
            "held_keys": list((held_state or {}).get("keys", ())),
            "held_buttons": list((held_state or {}).get("buttons", ())),
            "pointer": _confirmed_pointer(held_state, execution),
            "wheel": _confirmed_wheel(dispatch),
            "error": None if accepted else (errors[0] if errors else None),
        })
    if accepted and dispatch and not execution.get("program_owner"):
        execution_event = {
            "execution_id": execution_id, "parent_execution_id": execution.get("parent_execution_id"),
            "gca_action_id": execution.get("gca_action_id"),
            "script_execution_id": execution.get("script_execution_id"),
            "script_step_index": execution.get("script_step_index"),
            "script_id": execution.get("script_id"),
            "request_id": execution.get("request_id"), "proposal_id": execution.get("proposal_id"),
            "controller_id": execution.get("controller_id"), "candidate_id": execution.get("candidate_id"),
            "candidate_trial_id": execution.get("candidate_trial_id"),
            "pre_action_observation_id": execution.get("observation_id"),
            "intended_effect": execution.get("intended_effect"),
            "component_influence": dict(execution.get("component_influence", {}))
                if isinstance(execution.get("component_influence"), Mapping) else {},
            "context_key": execution.get("candidate_context_key"),
            "state": program_state,
            "started_at_monotonic_s": timing["started_at_monotonic_s"],
            "started_frame": timing["started_frame"],
            "start_frame_confirmed": timing["start_frame_confirmed"],
            "start_frame_timing_source": timing["start_frame_timing_source"],
            "observed_frame": frame,
            "observed_at_monotonic_s": observed_at,
            "completed_at_monotonic_s": (timing["terminated_at_monotonic_s"]
                if program_state == "completed" else None),
            "terminated_at_monotonic_s": (timing["terminated_at_monotonic_s"]
                if program_state == "completed" else None),
            "terminated_frame": (timing["terminated_frame"]
                if program_state == "completed" else None),
            "termination_timing_source": (timing["termination_timing_source"]
                if program_state == "completed" else None),
            "frame_duration_ms": 1000.0 / max(1.0, fps),
            "actual_input": bool(dispatch), "owner": execution.get("mode"),
            "held_keys": list((held_state or {}).get("keys", ())),
            "held_buttons": list((held_state or {}).get("buttons", ())),
            "pointer": _confirmed_pointer(held_state, execution),
            "wheel": _confirmed_wheel(dispatch),
        }
        execution_events.append(execution_event)
    if accepted and not execution_events:
        # Keep the observation/action association for accepted non-input
        # decisions (for example, an intentional wait). This lets policies
        # validate the exact decision whose physical input state is empty.
        execution_events.append({
            "execution_id": execution_id,
            "gca_action_id": execution.get("gca_action_id"),
            "request_id": execution.get("request_id"), "proposal_id": execution.get("proposal_id"),
            "controller_id": execution.get("controller_id"),
            "pre_action_observation_id": execution.get("observation_id"),
            "candidate_id": execution.get("candidate_id"),
            "state": "completed", "actual_input": bool(dispatch),
            "started_at_monotonic_s": timing["started_at_monotonic_s"],
            "started_frame": timing["started_frame"],
            "start_frame_confirmed": timing["start_frame_confirmed"],
            "start_frame_timing_source": timing["start_frame_timing_source"],
            "terminated_at_monotonic_s": timing["terminated_at_monotonic_s"],
            "terminated_frame": timing["terminated_frame"],
            "termination_timing_source": timing["termination_timing_source"],
            "observed_at_monotonic_s": observed_at, "observed_frame": frame,
            "held_keys": list((held_state or {}).get("keys", ())),
            "held_buttons": list((held_state or {}).get("buttons", ())),
            "pointer": _confirmed_pointer(held_state, execution),
            "wheel": _confirmed_wheel(dispatch),
        })
    for event in dispatch:
        event["held_keys"] = list((held_state or {}).get("keys", ()))
        event["held_buttons"] = list((held_state or {}).get("buttons", ()))
        event["request_id"] = execution.get("request_id")
        event["proposal_id"] = execution.get("proposal_id")
        event["action_purpose"] = execution.get("action_purpose")
        event["lifecycle_state"] = execution.get("lifecycle_state")
    for event in execution_events:
        event["action_purpose"] = execution.get("action_purpose")
        event["lifecycle_state"] = execution.get("lifecycle_state")
    return ActionOutcome(
        actions=actions,
        completed=accepted,
        errors=errors,
        program_status=program_state if execution.get("program_owner") else
            "completed" if accepted else "failed",
        input_events=tuple(dispatch),
        execution_events=tuple(execution_events),
    )


def _confirm_execution_start_frame(execution: dict[str, Any],
                                   last_action: Mapping[str, Any],
                                   active_program: dict[str, Any] | None) -> None:
    """Attach the runtime-confirmed start frame without assuming a program exists."""
    frame = last_action.get("frame")
    if last_action.get("ok") is not True or not isinstance(frame, (int, float)):
        return
    if execution.get("program_owner"):
        if (isinstance(active_program, dict) and
                execution.get("execution_id") == active_program.get("execution_id") and
                not active_program.get("start_frame_confirmed")):
            active_program["started_frame"] = int(frame)
            execution["started_frame"] = int(frame)
            active_program["start_frame_timing_source"] = "runtime_last_action_frame"
            execution["start_frame_timing_source"] = "runtime_last_action_frame"
            execution["start_frame_confirmed"] = True
            active_program["start_frame_confirmed"] = True
        return
    execution["started_frame"] = int(frame)
    execution["start_frame_confirmed"] = True
    execution["start_frame_timing_source"] = "runtime_last_action_frame"


def _episode_is_new(previous: Any, observation: Any, previous_game_id: str | None,
                    current_game_id: str | None) -> bool:
    if previous is None or current_game_id != previous_game_id:
        return True
    elapsed, old_elapsed = float(getattr(observation, "elapsed_s", 0)), float(
        getattr(previous, "elapsed_s", 0))
    if elapsed < old_elapsed:
        return True
    return elapsed == old_elapsed and not getattr(observation, "last_action", None)


def _agent_metric_snapshot(harness: Any) -> dict[str, Any]:
    """Persist capability counters needed to interpret the event trace."""
    from collections.abc import Mapping as MappingABC
    from dataclasses import asdict, is_dataclass
    raw = getattr(harness, "metrics", {})
    if not isinstance(raw, MappingABC):
        raw = {}
    prefixes = ("lifecycle", "cpu_", "owner_transitions", "objective_reward", "spatial", "tactical", "entity_",
        "inference_", "action_effect", "controller", "macro", "response_",
        "capability_request", "visual_signatures", "rejection", "effective_actions",
        "model_calls", "tokens", "decision_", "context_", "gamescaling_", "http_requests",
        "prompt_tokens", "completion_tokens")
    selected = {key: value for key, value in raw.items()
                if key == "tactical" or key.startswith(prefixes)}
    agent_kind = getattr(harness, "controller_id", None)
    if agent_kind is not None:
        selected["agent_kind"] = agent_kind
    worker = getattr(harness, "tactical_worker", None)
    if worker is not None:
        selected["tactical_worker"] = getattr(worker, "metrics", {})
    visual_workers = {}
    assessor = getattr(getattr(harness, "explorer", None), "assessor", None)
    for name, worker in (("assessment", getattr(assessor, "worker", None)),
                         ("entity", getattr(harness, "entity_worker", None))):
        if worker is not None:
            snapshot = getattr(worker, "performance_snapshot", None)
            visual_workers[name] = snapshot() if callable(snapshot) else {}
    if visual_workers:
        selected["visual_workers"] = visual_workers

    def safe(value: Any, depth: int = 0) -> Any:
        if depth > 12:
            return "<depth-limit>"
        if value is None or isinstance(value, (str, bool, int)):
            return value
        if isinstance(value, float):
            return value if math.isfinite(value) else None
        if isinstance(value, Path):
            return str(value)
        if is_dataclass(value):
            return safe(asdict(value), depth + 1)
        if isinstance(value, MappingABC):
            return {str(key): safe(item, depth + 1) for key, item in value.items()}
        if isinstance(value, (list, tuple, set, frozenset)):
            return [safe(item, depth + 1) for item in list(value)[-2000:]]
        return repr(value)[:500]

    return safe(selected)


_LIFECYCLE_KEY_PATTERN = re.compile(
    r"\b(?:press|tap|hit)\s+(?:the\s+)?"
    r"['\"]?(Arrow(?:Left|Right|Up|Down)|Space(?:bar)?|Enter|Return|Escape|Esc|[A-Za-z])['\"]?"
    r"(?:\s+key)?\s+(?:to\s+(?:start|begin|restart|resume|continue|play(?:\s+again)?)|"
    r"again\s+after\s+(?:dying|death|failure|game\s+over))\b", re.I)

_LIFECYCLE_CLICK_BOUNDARY = r"(?=\s*(?:[.!?,;:\n]|$)|\s+and\b)"
_LIFECYCLE_CLICK_PATTERN = re.compile(
    r"\b(?:click|tap|select|choose)\s+(?:(?:on|the)\s+)*"
    r"(?:button\s+(?:labelled|labeled|named)\s+)?['\"]?"
    r"(?:play again|try again|start|begin|restart|continue|play|ok)\b"
    r"['\"]?(?:\s+button\b)?"
    r"(?:\s+to\s+(?:start|begin|restart|resume|continue|play)\b|"
    r"(?=\s+(?:when|after)\b|\s+on\s+(?:the\s+)?(?:title|start|restart|game over)\s+screen\b)|"
    rf"{_LIFECYCLE_CLICK_BOUNDARY})"
    r"|\b(?:click|tap)\s+to\s+(?:start|begin|restart|resume|continue|play(?:\s+again)?)\b"
    rf"(?:\s+the\s+game)?{_LIFECYCLE_CLICK_BOUNDARY}",
    re.I)


def _public_control_profile(controls_text: str, tools: Any) -> tuple[set[str], bool, dict[str, str]]:
    """Derive ordinary key, lifecycle-key and mouse permissions from public controls."""
    lifecycle_keys = {key for match in _LIFECYCLE_KEY_PATTERN.findall(controls_text)
                      if (key := normalize_key(match))}
    tool_names = {str(getattr(item, "name", "")) for item in tools or ()}
    mouse_available = bool(tool_names & {"click", "drag", "move", "sequence"})
    mouse_described = bool(re.search(
        r"\b(?:mouse|click(?:s|ed|ing)?|left[- ]click|right[- ]click)\b",
        controls_text, re.I))
    allow_mouse = mouse_available and mouse_described

    discrete_controls = bool(re.search(
        r"\b(?:one|a\s+single|single)\s+(?:grid\s+)?step\s+per\s+press\b|"
        r"\bpresses?\s+(?:made\s+)?while\s+.{1,80}\b(?:ignored|dropped)\b",
        controls_text, re.I))
    semantics: dict[str, str] = {}
    if discrete_controls and re.search(r"\barrows?\b", controls_text, re.I):
        semantics.update({key: "discrete" for key in
            ("ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight")})
    return lifecycle_keys, allow_mouse, semantics


def _build_context(observation: Any, *, episode_id: str, runtime: OfficialGGARuntime,
                   tools: Any, separate_lifecycle_clicks: bool = False) -> HarnessContext:
    info = dict(getattr(observation, "info", {}) or {})
    image_width, image_height = _frame_image(bytes(observation.image))
    width, height = int(info.get("width") or image_width), int(info.get("height") or image_height)
    game_id = str(info.get("game_id") or "unknown-game")
    description = str(info.get("description") or "")
    controls_text = str(info.get("controls") or "")
    text = f"{description}\n{controls_text}"
    gameplay_controls = (_LIFECYCLE_CLICK_PATTERN.sub("", controls_text)
        if separate_lifecycle_clicks else controls_text)
    lifecycle_keys, allow_mouse, input_semantics = _public_control_profile(gameplay_controls, tools)
    lifecycle_clicks = (any(getattr(tool, "name", None) in {"click", "sequence"}
        for tool in tools or ()) if separate_lifecycle_clicks and
        _LIFECYCLE_CLICK_PATTERN.search(text) else None)
    lifecycle_keys.update(key for match in _LIFECYCLE_KEY_PATTERN.findall(description)
        if (key := normalize_key(match)))
    # Parse gameplay permissions after removing lifecycle-only clauses. If the
    # same key is separately documented for gameplay, it remains in allowed_keys
    # alongside lifecycle_keys and the V4 controller can enforce lifecycle ownership.
    gameplay_text = _LIFECYCLE_KEY_PATTERN.sub('', text)
    if separate_lifecycle_clicks:
        gameplay_text = _LIFECYCLE_CLICK_PATTERN.sub("", gameplay_text)
    control_profile = RoleControls(allow_clicks=allow_mouse,
                                   input_semantics=input_semantics)
    parsed = AdaptiveExplorer.build_action_space(control_profile, gameplay_text,
        max_actions=128, max_keys_per_action=2)
    allowed_keys = {key for item in parsed
                    for key in (*item.get("keys", ()), item.get("key")) if key}
    controls = RoleControls(allowed_keys=allowed_keys, allow_clicks=allow_mouse,
                           hold_duration=0.2, input_semantics=input_semantics,
                           lifecycle_keys=lifecycle_keys, allow_lifecycle_clicks=lifecycle_clicks)
    definition = GameDefinition(
        game_name=str(info.get("title") or game_id),
        game_rules=description,
        game_roles=[PlayerRole(
            name="player", controls=controls,
            context=RoleContext(role_description=description, control_notes=controls_text),
        )],
        width=width,
        height=height,
    )
    task_prompt = "\n".join(part for part in (description, f"Controls: {controls_text}" if controls_text else "") if part)
    from harnesses.base import PublicTaskInstructions
    return HarnessContext(
        game_id=game_id,
        game=definition,
        task=PublicTaskInstructions(task_prompt=task_prompt),
        action_contract=ActionContract(max_actions=1, duration_policy="optional"),
        seed=None,
    )


def _duration_ms(action: Mapping[str, Any], *, default: int = 200) -> int:
    value = action.get("duration_ms")
    if value is not None:
        return max(0, min(10_000, round(float(value))))
    value = action.get("duration", action.get("duration_s"))
    if value is None:
        return default
    return max(0, min(10_000, round(float(value) * 1000)))


def _pixel_coordinates(action: Mapping[str, Any], width: int, height: int) -> dict[str, int]:
    coords: dict[str, int] = {}
    normalized = action.get("coordinate_space") == "normalized"
    for key, limit in (("x", width), ("x1", width), ("x2", width),
                       ("y", height), ("y1", height), ("y2", height)):
        if key not in action:
            continue
        value = float(action[key])
        if normalized:
            value *= max(0, limit - 1)
        coords[key] = max(0, min(limit - 1, round(value)))
    return coords


def _sequence_step(action: Mapping[str, Any], width: int, height: int) -> dict[str, Any]:
    kind = str(action.get("action") or "")
    coords = _pixel_coordinates(action, width, height)
    keys: list[str] = []
    buttons: list[str] = []
    step: dict[str, Any] = {"keys": keys, "buttons": buttons,
                            "duration_ms": _duration_ms(action, default=1)}
    if kind == "press_key":
        keys = [str(action.get("key"))]
    elif kind in {"press_keys", "set_keys"}:
        raw = action.get("keys", ())
        keys = [raw] if isinstance(raw, str) else [str(key) for key in raw]
    elif kind in {"key_chunk", "lumine_slice"}:
        raw = action.get("keys", ())
        keys = [raw] if isinstance(raw, str) else [str(key) for key in raw]
        raw_buttons = action.get("buttons", ())
        buttons = [raw_buttons] if isinstance(raw_buttons, str) else [str(button) for button in raw_buttons]
    elif kind in {"click", "click_hold"}:
        buttons = [str(action.get("button") or "left")]
    elif kind == "drag":
        buttons = [str(action.get("button") or "left")]
        if "x1" in coords:
            coords["x"], coords["y"] = coords.pop("x1"), coords.pop("y1")
    elif kind == "scroll":
        raise ValueError("scroll cannot be represented inside an official GGA sequence")
    elif kind in {"wait", "mouse_move"}:
        pass
    else:
        raise ValueError(f"unsupported canonical action for GGA sequence: {kind!r}")
    step["keys"], step["buttons"] = keys, buttons
    step.update({key: coords[key] for key in ("x", "y") if key in coords})
    if "x2" in coords:
        step["x"], step["y"] = coords.get("x", 0), coords.get("y", 0)
        step["x2"], step["y2"] = coords["x2"], coords["y2"]
    return step


_SHIFTED_TEXT_KEYS = {
    "!": "1", "@": "2", "#": "3", "$": "4", "%": "5",
    "^": "6", "&": "7", "*": "8", "(": "9", ")": "0",
    "_": "-", "+": "=", "{": "[", "}": "]", "|": "\\",
    ":": ";", '"': "'", "<": ",", ">": ".", "?": "/", "~": "`",
}


def _typed_text_steps(text: str, duration_ms: int, protocol: Any) -> list[dict[str, Any]]:
    """Compile printable text to complete key states supported by GGA sequences."""
    steps: list[dict[str, Any]] = []
    for char in text:
        if char in {"\n", "\r"}:
            key, shift = "Enter", False
        elif char == "\t":
            key, shift = "Tab", False
        elif char == " ":
            key, shift = "Space", False
        elif char.isascii() and char.isalpha():
            key, shift = char.lower(), char.isupper()
        elif char in _SHIFTED_TEXT_KEYS:
            key, shift = _SHIFTED_TEXT_KEYS[char], True
        elif char.isascii() and char.isprintable():
            key, shift = char, False
        else:
            raise ValueError(f"official GGA cannot type non-ASCII character {char!r}")
        keys = [key, "Shift"] if shift else [key]
        if any(not protocol.valid_key(item) for item in keys):
            raise ValueError(f"official GGA does not accept typed key {char!r}")
        steps.append({"keys": keys, "buttons": [], "duration_ms": duration_ms})
    return steps


def canonical_actions_to_gga(
    actions: list[Mapping[str, Any]] | tuple[Mapping[str, Any], ...],
    *, runtime: OfficialGGARuntime,
    width: int,
    height: int,
    meta: Mapping[str, Any] | None = None,
) -> Any:
    """Translate canonical GCA actions to an API-1.3 official Action."""
    runtime.activate()
    protocol = runtime.protocol
    actions = [dict(action) for action in actions]
    # GGA exposes scrolling as a first-class tool, not as a sequence-step field.
    # Preserve Lumine's positive-up wheel convention (GGA positive dy is down).
    chunk_action = next((action for action in actions if action.get("action") in
        {"lumine_chunk", "gamescaling_chunk"}), None)
    if chunk_action is not None:
        wheel_steps = [step for step in chunk_action.get("steps", ()) if int(step.get("wheel", 0))]
        if wheel_steps:
            if any(step.get("keys") or step.get("buttons") for step in chunk_action.get("steps", ())):
                raise ValueError("GGA protocol cannot combine wheel and keyboard input in one action")
            wheel_values = [int(step.get("wheel", 0)) for step in wheel_steps]
            all_steps = list(chunk_action.get("steps", ()))
            total_wheel = (wheel_values[0] if len(wheel_values) == len(all_steps)
                and len(set(wheel_values)) == 1 else sum(wheel_values))
            x, y = chunk_action.get("mouse_endpoint", (width // 2, height // 2))
            tool, params = "scroll", {"x": int(x), "y": int(y), "dy": -total_wheel}
            checked = protocol.validate(tool, params, width, height)
            return protocol.Action(tool, checked, dict(meta or {}))
    expanded: list[dict[str, Any]] = []
    preserve_final_hold = any(action.get("action") in {"lumine_chunk", "gamescaling_chunk"}
                              for action in actions)
    for action in actions:
        if action.get("action") == "type":
            text = action.get("text")
            if not isinstance(text, str):
                raise ValueError("canonical type action requires string text")
            expanded.extend({"action": "set_keys", "keys": step["keys"],
                             "duration_ms": step["duration_ms"]}
                            for step in _typed_text_steps(text, _duration_ms(action, default=50),
                                                          protocol))
        elif action.get("action") == "key_chunk":
            for step in action.get("steps", ()):
                expanded.append({"action": "set_keys", "keys": step.get("keys", ()),
                                 "duration_ms": step.get("duration_ms"),
                                 "duration": step.get("duration", 0.2),
                                 **{key: step[key] for key in ("x", "y") if key in step}})
        elif action.get("action") in {"lumine_chunk", "gamescaling_chunk"}:
            for step in action.get("steps", ()):
                expanded.append({"action": "lumine_slice", **dict(step)})
        else:
            expanded.append(action)
    actions = expanded
    if not actions:
        tool, params = "skip", {}
    elif len(actions) > 1 or actions[0].get("action") in {
            "press_keys", "set_keys", "key_chunk", "lumine_slice", "type"}:
        steps = [_sequence_step(action, width, height) for action in actions]
        if not steps or len(steps) > int(getattr(protocol, "MAX_STEPS", 200)):
            raise ValueError("GCA action program exceeds official GGA sequence limits")
        if (steps[-1].get("keys") or steps[-1].get("buttons")) and not preserve_final_hold:
            steps.append({"keys": [], "buttons": [], "duration_ms": 0})
        tool, params = "sequence", {"steps": steps}
    else:
        action = actions[0]
        kind = str(action.get("action") or "")
        coords = _pixel_coordinates(action, width, height)
        duration = _duration_ms(action, default=50 if kind in {"click", "press_key"} else 200)
        if kind == "click":
            if duration > 100:
                tool, params = "drag", {"x": coords["x"], "y": coords["y"],
                    "x2": coords["x"], "y2": coords["y"], "hold_ms": duration,
                    "button": action.get("button", "left")}
            else:
                tool, params = "click", {"x": coords["x"], "y": coords["y"]}
                if action.get("button"):
                    params["button"] = action["button"]
        elif kind == "click_hold":
            tool, params = "drag", {"x": coords["x"], "y": coords["y"],
                "x2": coords["x"], "y2": coords["y"], "hold_ms": duration,
                "button": action.get("button", "left")}
        elif kind == "mouse_move":
            tool, params = "move", {"x": coords["x"], "y": coords["y"]}
        elif kind == "drag":
            tool, params = "drag", {"x": coords["x1"], "y": coords["y1"],
                "x2": coords["x2"], "y2": coords["y2"], "hold_ms": duration,
                "button": action.get("button", "left")}
        elif kind == "scroll":
            tool, params = "scroll", {"x": coords.get("x", 0), "y": coords.get("y", 0),
                "dx": int(action.get("delta_x", 0)), "dy": int(action.get("delta_y", 0))}
        elif kind == "press_key":
            tool, params = "press_key", {"key": action["key"], "hold_ms": max(1, duration)}
        elif kind == "press_keys":
            tool, params = "hold_keys", {"keys": action["keys"], "duration_ms": max(1, duration)}
        elif kind == "wait":
            tool, params = "wait", {"duration_ms": max(1, duration),
                                     "release_inputs": bool(action.get("release_inputs", False))}
        else:
            raise ValueError(f"unsupported canonical action for official GGA: {kind!r}")
    checked = protocol.validate(tool, params, width, height)
    return protocol.Action(tool, checked, dict(meta or {}))


def _default_harness_factory(config: Mapping[str, Any]) -> Any:
    kind = str(config.get("agent_kind", "hybrid"))
    seed = int(config.get("seed", 67))
    if kind == "lumine2":
        from agents.lumine2_cpu import make_lumine2_cpu_policy
        return make_lumine2_cpu_policy(dict(config), standalone=True)
    if kind == "lumine2-cpu":
        from agents.lumine2_cpu import make_lumine2_cpu_policy
        return make_lumine2_cpu_policy(dict(config))
    if kind == "gamescaling":
        from agents.gamescaling import make_gamescaling_policy
        return make_gamescaling_policy(dict(config))
    if kind == "gcastarter":
        if config.get("gcastarter_architecture") == "target_v4":
            from agents._gcav4.agent import GcaV4Policy
            return GcaV4Policy(dict(config))
        if str(config.get("gcastarter_architecture", "v1")) in {
                "strategic_scripts", "script_v2"}:
            from agents._gcastarter.agent import GcaStarterGameplayPolicy
            return GcaStarterGameplayPolicy(dict(config))
        from agents.gcastarter import make_gcastarter_policy
        return make_gcastarter_policy(dict(config))
    if kind == "cpu-explorer":
        return AdaptiveExplorer(ExplorerConfig(seed=seed))
    if kind == "vlm":
        from harnesses.vlm import VLMConfig, VLMHarness
        return VLMHarness(model_id=str(config.get("model_id")),
                          config=VLMConfig(
                              history_steps=int(config.get("history_steps", 50)),
                              images_max=int(config.get("history_images", 6)),
                              thinking=config.get("thinking"),
                              sampling=dict(config.get("vlm_sampling") or {})))
    if kind != "hybrid":
        raise ValueError(f"unsupported GGA GCA agent kind: {kind!r}")
    from harnesses.hybrid import HybridHarness
    from harnesses.vlm import VLMConfig
    model_id = str(config.get("model_id") or os.environ.get("GCA_MODEL_PROFILE") or
                   "catalog/models/game2player-4b.yaml")
    vlm_config = VLMConfig(
        history_steps=int(config.get("history_steps", 50)),
        images_max=int(config.get("history_images", 6)),
        thinking=config.get("thinking"),
        sampling=dict(config.get("vlm_sampling") or {}),
    )
    options = dict(config.get("hybrid_options") or {})
    if config.get("tactical_config") is not None:
        options.setdefault("tactical_config", config["tactical_config"])
    options.setdefault("response_mode", str(config.get("response_mode", "strategic")))
    options.setdefault("lifecycle_enabled", bool(config.get("lifecycle_enabled", True)))
    options.setdefault("action_rejection_enabled", bool(config.get("action_rejection_enabled", True)))
    if config.get("capabilities") is not None:
        options.setdefault("capabilities", config["capabilities"])
    return HybridHarness(
        model_id=model_id,
        config=vlm_config,
        explorer_config=ExplorerConfig(seed=seed),
        **options,
    )


class GGAAgentAdapter:
    """Stateful GCA controller behind the official synchronous Agent.step API."""

    def __init__(self, *, runtime: OfficialGGARuntime | None = None,
                 harness: Any | None = None,
                 harness_factory: Callable[[], Any] | None = None,
                 decision_timeout_s: float = 0.15,
                 config: Mapping[str, Any] | None = None):
        if not 0 < decision_timeout_s <= 0.2:
            raise ValueError("decision_timeout_s must be in (0, 200 ms]")
        self.runtime = (runtime or discover_official_gga_runtime()).activate()
        self.config = dict(config or {})
        self.decision_timeout_s = decision_timeout_s
        self.harness_factory = harness_factory or (lambda: _default_harness_factory(self.config))
        self.harness = harness if harness is not None else self.harness_factory()
        self.loop = _AsyncLoop()
        self._pending_future: Future | None = None
        self._pending_kind: str | None = None
        self._pending_started_monotonic_s: float | None = None
        self._pending_completed_monotonic_s: float | None = None
        self._pending_observation_id: str | None = None
        self._pending_lumine_state: dict[str, Any] | None = None
        self._screenshot_temp = tempfile.TemporaryDirectory(prefix="gca-official-gga-")
        self.screenshot_root = Path(self._screenshot_temp.name)
        self._previous_observation: Any | None = None
        self._previous_game_id: str | None = None
        self._previous_execution: dict[str, Any] | None = None
        self._lumine_observation_index = 0
        self._lumine_execution_history: list[dict[str, Any]] = []
        self._lumine_history_frame: dict[str, Any] | None = None
        self._gamescaling_observation_index = 0
        self._gamescaling_execution_history: list[dict[str, Any]] = []
        self._gamescaling_history_frame: dict[str, Any] | None = None
        self._episode_counter = 0
        self.episode_id: str | None = None
        self.current_game_id: str | None = None
        self._scene_generation = 0
        self._gca_activated = False
        self._gca_activation_started = False
        self._gca_activation_attempted = False
        self._activation_task: asyncio.Task | None = None
        self._transition_task: asyncio.Task | None = None
        self._prepared = False
        self._active_program: dict[str, Any] | None = None
        self._last_lumine_action: dict[str, Any] | None = None
        self._closed = False
        self._trace = None
        self._trace_error: str | None = None
        self._executor_shutdown_verified = False
        self._run_id = os.environ.get("GCA_GGA_RUN_ID", "local")
        self._trace_root = Path(os.environ.get("GCA_GGA_TRACE_ROOT", self.screenshot_root / "traces"))
        self._artifact_profile = os.environ.get("GCA_GGA_ARTIFACT_PROFILE", "lean")
        self._selected_screenshot_elapsed = float("-inf")
        self._last_metrics_snapshot_elapsed = float("-inf")
        self._screenshot_persist_executor: ThreadPoolExecutor | None = None
        self._screenshot_persist_jobs: dict[str, dict[str, Any]] = {}

    def _skip(self, reason: str | None = None) -> Any:
        meta = {"source": "gca", "reason": reason} if reason else {}
        return self.runtime.protocol.Action("skip", {}, meta)

    def _report_runtime_failure(self, stage: str, exc: BaseException, *,
                                fallback: str | None = None) -> None:
        detail = {"stage": stage, "error_type": type(exc).__name__, "error": str(exc)}
        if fallback:
            detail["fallback"] = fallback
        LOGGER.error("GCA runtime failure at %s: %s: %s%s", stage,
                     type(exc).__name__, exc,
                     f"; fallback: {fallback}" if fallback else "",
                     exc_info=(type(exc), exc, exc.__traceback__))
        if getattr(self, "_trace", None) is not None:
            try:
                self._trace.emit("runtime.failure", detail, critical=True)
            except Exception:
                LOGGER.exception("Could not persist GCA runtime failure event for %s", stage)

    def _new_episode(self, obs: Any, game_id: str) -> None:
        previous_future, previous_kind = self._pending_future, self._pending_kind
        had_prior_episode = self.episode_id is not None
        was_activated = self._gca_activated
        self._episode_counter += 1
        self.current_game_id = game_id
        self.episode_id = f"gga-{self._episode_counter}:{game_id}"
        self._scene_generation = 0
        self._previous_execution = None
        self._lumine_observation_index = 0
        self._lumine_execution_history.clear()
        self._lumine_history_frame = None
        self._gamescaling_observation_index = 0
        self._gamescaling_execution_history.clear()
        self._gamescaling_history_frame = None
        self._last_lumine_action = None
        self._pending_lumine_state = None
        from agents._gcav4.agent import GcaV4Policy
        context = _build_context(obs, episode_id=self.episode_id, runtime=self.runtime,
                                 separate_lifecycle_clicks=isinstance(self.harness, GcaV4Policy),
                                 tools=self.runtime.protocol.tools(
                                     int(obs.info.get("width") or _frame_image(bytes(obs.image))[0]),
                                     int(obs.info.get("height") or _frame_image(bytes(obs.image))[1])))

        # Episode cleanup can take longer than the 200 ms gameplay interval. Do
        # it asynchronously and return official skip actions while the new
        # episode is being activated, rather than letting a timeout escape
        # Agent.step and corrupt the official runner's persistent Agent session.
        if had_prior_episode and (was_activated or previous_future is not None):
            self._set_pending_future(self.loop.submit(self._finish_and_start_episode(
                game_id, context, previous_future, previous_kind)), "episode_transition")
            return

        self._terminalize_program_at_episode_end()
        if self._trace is not None:
            self._executor_shutdown_verified = had_prior_episode
            self._close_trace()
        self._open_trace(game_id)
        self._set_pending_future(self.loop.submit(self._activate_episode(context)), "activate")

    async def _finish_and_start_episode(self, game_id: str, context: HarnessContext,
                                        previous_future: Future | None,
                                        previous_kind: str | None) -> None:
        self._transition_task = asyncio.current_task()
        try:
            await self._finish_and_start_episode_impl(game_id, context,
                previous_future, previous_kind)
        finally:
            self._transition_task = None

    async def _finish_and_start_episode_impl(self, game_id: str, context: HarnessContext,
                                             previous_future: Future | None,
                                             previous_kind: str | None) -> None:
        if previous_future is not None:
            try:
                await asyncio.wrap_future(previous_future)
                if previous_kind == "activate":
                    self._gca_activated = True
            except Exception as exc:
                # A failed stale decision/activation must not block cleanup and
                # activation for the next official episode.
                self._report_runtime_failure("episode_transition_previous_operation", exc,
                    fallback=f"continue episode transition after failed {previous_kind or 'operation'}")
        if self._gca_activated or self._gca_activation_started:
            try:
                await self._finish_episode()
            except Exception as exc:
                self._report_runtime_failure("episode_transition_cleanup", exc,
                    fallback="continue activation after finalization cleanup")
            finally:
                self._gca_activated = False
                self._gca_activation_started = False
        self._terminalize_program_at_episode_end()
        if self._trace is not None:
            self._executor_shutdown_verified = True
            self._close_trace()
        self._open_trace(game_id)
        await self._activate_episode(context)

    async def _activate_episode(self, context: HarnessContext) -> None:
        self._gca_activation_attempted = True
        self._gca_activation_started = True
        self._activation_task = asyncio.current_task()
        try:
            prepare = getattr(self.harness, "prepare_runtime", None)
            if prepare is not None and not self._prepared:
                await prepare()
                self._prepared = True
            activate = getattr(self.harness, "activate", None)
            if activate is not None:
                await activate(context)
            else:
                await self.harness.reset(context)
            self._gca_activated = True
        except BaseException:
            try:
                await asyncio.shield(self._finish_episode())
            except BaseException as cleanup_error:
                self._report_runtime_failure("partial_activation_cleanup", cleanup_error,
                    fallback="continue reporting activation failure after cleanup attempt")
            finally:
                self._gca_activated = False
                self._gca_activation_started = False
            raise
        finally:
            self._activation_task = None
        self._gca_activation_started = False

    async def _cancel_activation_and_wait(self) -> None:
        task = self._transition_task or self._activation_task
        if task is None or task.done() or task is asyncio.current_task():
            return
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)

    async def _finish_episode(self) -> None:
        finish = getattr(self.harness, "finish_episode", None)
        if finish is not None:
            await finish()

    def _wait_future(self, future: Future, kind: str) -> Any:
        try:
            return future.result(timeout=self.decision_timeout_s)
        except FutureTimeout:
            self._set_pending_future(future, kind)
            raise

    def _set_pending_future(self, future: Future, kind: str) -> None:
        self._pending_future, self._pending_kind = future, kind
        self._pending_completed_monotonic_s = None
        future.add_done_callback(self._mark_pending_completed)

    def _mark_pending_completed(self, _future: Future) -> None:
        self._pending_completed_monotonic_s = time.monotonic()

    def _attach_discarded_decision_feedback(self, observation, proposal,
                                            source_observation_id, reason):
        decision = getattr(proposal, "decision", proposal)
        metadata = getattr(decision, "provider_metadata", None)
        metadata = metadata if isinstance(metadata, Mapping) else {}
        action_id = metadata.get("gca_action_id")
        if not action_id:
            return observation
        event = {"execution_id": f"discarded:{uuid.uuid4().hex}",
            "gca_action_id": str(action_id),
            "source_observation_id": source_observation_id,
            "pre_action_observation_id": source_observation_id,
            "action_purpose": metadata.get("action_purpose"),
            "lifecycle_state": metadata.get("lifecycle_state"),
            "state": "cancelled", "actual_input": False, "error": reason}
        if self._trace is not None:
            self._trace.emit("action.execution_feedback", event,
                elapsed_s=getattr(observation, "t", None),
                correlations={key: event[key] for key in
                    ("execution_id", "gca_action_id", "source_observation_id")
                    if event.get(key)}, critical=True)
        outcome = observation.action_outcome
        if outcome is None:
            outcome = ActionOutcome(completed=False,
                errors=("pending decision discarded before dispatch",),
                program_status="cancelled", program_reason=reason,
                execution_events=(event,))
        else:
            outcome = replace(outcome, completed=False,
                errors=(*outcome.errors, "pending decision discarded before dispatch"),
                execution_events=(*outcome.execution_events, event))
        return replace(observation, action_outcome=outcome)

    def _open_trace(self, game_id: str) -> None:
        try:
            from tools.trace.writer import TraceWriter
            self._trace = TraceWriter(
                self._trace_root / "episodes" / f"{self._run_id}_{game_id}",
                run_id=self._run_id,
                game_id=game_id,
                episode_id=str(self.episode_id),
                artifact_profile=self._artifact_profile,
                compact_gcastarter_v2=bool(getattr(self.harness, "strategic_scripts_enabled", False)),
                trace_metadata=({"screenshot_capture": {"format": "jpeg",
                    "selection_interval_s": 5.0, "pre_action_capture": True,
                    "timestamp_source": "official_gga_frame_delivery"}}
                    if bool(getattr(self.harness, "strategic_scripts_enabled", False)) else None),
            )
            setattr(self.harness, "trace_writer", self._trace)
            if not bool(getattr(self.harness, "strategic_scripts_enabled", False)):
                self._trace.emit("episode.started", {"agent": "gca",
                    "runtime": self.runtime.identity}, critical=True)
            self._last_metrics_snapshot_elapsed = float("-inf")
            self._trace_error = None
        except Exception as exc:
            self._trace = None
            self._trace_error = f"{type(exc).__name__}: {exc}"
            self._report_runtime_failure(f"trace_initialization:{game_id}", exc,
                                         fallback="continue gameplay without trace")

    def _selected_screenshot(self, observation: HarnessObservation, elapsed_s: float, *,
                             force: bool = False) -> str | None:
        if not force and elapsed_s - self._selected_screenshot_elapsed < 5.0:
            return None
        if not force:
            self._selected_screenshot_elapsed = elapsed_s
        target = self._trace_root / "episodes" / f"{self._run_id}_{self.current_game_id}" / "screenshots" / (
            f"frame-{observation.frame_number:09d}.jpg")
        image_bytes = getattr(observation, "image_bytes", None)
        if self._is_lumine2_controller() and image_bytes is not None:
            relative = str(target.relative_to(self._trace_root))
            if target.is_file() or relative in self._screenshot_persist_jobs:
                return relative
            if self._screenshot_persist_executor is None:
                self._screenshot_persist_executor = ThreadPoolExecutor(
                    max_workers=1, thread_name_prefix="gca-lumine-screenshot")
            queued_at = time.perf_counter()
            future = self._screenshot_persist_executor.submit(
                _persist_screenshot, target, image_bytes, queued_at)
            self._screenshot_persist_jobs[relative] = {
                "future": future, "queued_at": queued_at,
                "observation_id": observation.observation_id,
                "frame_id": observation.frame_number, "elapsed_s": observation.t,
            }
            return relative
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = (image_bytes if image_bytes is not None else
                    Path(observation.screenshot_path).read_bytes())
            target.write_bytes(data)
            return str(target.relative_to(self._trace_root))
        except OSError:
            LOGGER.exception("Unable to retain selected screenshot for game %s", self.current_game_id)
            return None

    def _retain_pre_action_screenshot(self, observation: HarnessObservation) -> str | None:
        """Persist and trace the exact frame used to choose an impending action."""
        screenshot_ref = self._selected_screenshot(observation, observation.t, force=True)
        self._current_screenshot_ref = screenshot_ref
        already_on_observation = (
            bool(getattr(self.harness, "strategic_scripts_enabled", False)) and
            getattr(self, "_last_traced_observation_id", None) == observation.observation_id and
            getattr(self, "_last_traced_screenshot_ref", None) == screenshot_ref)
        if screenshot_ref and self._trace is not None and not already_on_observation:
            self._trace.emit("evidence.screenshot_retained", {
                "observation_id": observation.observation_id,
                "frame_id": observation.frame_number,
                "path": screenshot_ref,
                "role": "pre_action",
            }, elapsed_s=observation.t,
                correlations={"observation_id": observation.observation_id}, critical=True)
        return screenshot_ref

    def _trace_observation(self, observation: HarnessObservation, screenshot_ref: str | None,
                           *, paired_execution: Mapping[str, Any] | None = None) -> None:
        self._current_screenshot_ref = screenshot_ref
        writer = self._trace
        if writer is None:
            return
        self._last_traced_observation_id = observation.observation_id
        self._last_traced_screenshot_ref = screenshot_ref
        outcome = observation.action_outcome
        if outcome is not None:
            for input_event in outcome.input_events:
                # Keep the established event name consumed by ABTI and trace readers.
                writer.emit("input.dispatched", input_event,
                    elapsed_s=observation.t,
                    correlations={key: input_event[key] for key in
                        ("execution_id", "physical_dispatch_id", "gca_action_id",
                         "source_observation_id", "request_id", "proposal_id",
                         "script_execution_id", "script_step_index")
                        if input_event.get(key)}, critical=True)
            for execution_event in outcome.execution_events:
                writer.emit("action.execution_feedback", execution_event,
                    elapsed_s=observation.t,
                    correlations={key: execution_event[key] for key in
                        ("execution_id", "gca_action_id", "pre_action_observation_id",
                         "source_observation_id", "candidate_id", "request_id", "proposal_id",
                         "script_execution_id", "script_step_index") if execution_event.get(key)},
                    critical=True)
        observation_event = {
            "observation_id": observation.observation_id,
            "frame_id": observation.frame_number,
            "elapsed_s": observation.t,
            "screenshot": screenshot_ref,
            "capture_timestamp_uncertain": getattr(observation, "capture_timestamp_uncertain", False),
            **dict(getattr(observation, "runtime_timings", None) or {}),
        }
        if bool(getattr(self.harness, "strategic_scripts_enabled", False)):
            observation_event.update({
                "screenshot_retention_status": "retained" if screenshot_ref else "not_selected",
                "screenshot_role": "observation",
            })
        else:
            observation_event["capture_timestamp_source"] = "official_gga_frame_delivery"
        if (screenshot_ref and paired_execution and observation.action_outcome and
                observation.action_outcome.input_events):
            observation_event.update({
                "screenshot_role": "post_action",
                "paired_execution_id": paired_execution.get("execution_id"),
                "paired_pre_action_observation_id": paired_execution.get("observation_id"),
            })
        writer.emit("observation.available", observation_event, elapsed_s=observation.t,
            correlations={"observation_id": observation.observation_id})
        # The official runner may SIGTERM its persistent agent with only a
        # 250 ms grace period after the last episode. Keep a current, explicitly
        # partial metrics artifact so ABTI still has useful accounting if that
        # process is killed before normal cleanup can close the writer.
        if observation.t - self._last_metrics_snapshot_elapsed >= 5.0:
            snapshot_metrics = getattr(writer, "metrics_snapshot", None)
            if snapshot_metrics is not None:
                self._persist_trace_metrics(writer, snapshot_metrics(),
                                            persistence_status="in_progress",
                                            elapsed_s=observation.t)
                self._last_metrics_snapshot_elapsed = observation.t

    def _persist_trace_metrics(self, writer: Any, trace_metrics: Mapping[str, Any], *,
                               persistence_status: str, elapsed_s: float | None = None) -> None:
        from tools.trace.writer import _json_safe

        metrics = {**dict(trace_metrics), "trace_writer": dict(trace_metrics),
                   "agent_metrics": _agent_metric_snapshot(self.harness),
                   "persistence_status": persistence_status,
                   "finalized": persistence_status == "complete"}
        if elapsed_s is not None:
            metrics["snapshot_elapsed_gameplay_s"] = float(elapsed_s)
        target = writer.episode_dir / "trace_metrics.json"
        temporary = target.with_name(f".{target.name}.{os.getpid()}.tmp")
        try:
            serialized = json.dumps(_json_safe(metrics), indent=2, allow_nan=False) + "\n"
            with temporary.open("w", encoding="utf-8") as stream:
                stream.write(serialized)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, target)
        except (OSError, TypeError, ValueError) as exc:
            with contextlib.suppress(OSError):
                temporary.unlink()
            import sys
            print(f"GCA trace metrics persistence failed for {target}: {type(exc).__name__}: {exc}",
                  file=sys.stderr, flush=True)

    def _close_trace(self, *, timeout_s: float = 10.0) -> None:
        writer = self._trace
        self._flush_screenshot_persistence(writer, timeout_s=timeout_s)
        self._trace = None
        if writer is None:
            return
        held = getattr(self._previous_observation, "held", {}) or {}
        keys = sorted(str(key) for key in (held.get("keys", ()) if isinstance(held, Mapping) else ()))
        buttons = sorted(str(button) for button in (held.get("buttons", ()) if isinstance(held, Mapping) else ()))
        executor_shutdown = bool(getattr(self, "_executor_shutdown_verified", False))
        writer.emit("runtime.input_cleanup", {
            "status": "complete" if executor_shutdown else "unverified",
            "source": "official_gga_stop_and_browser_teardown",
            "executor_shutdown_verified": executor_shutdown,
            "held_before_teardown": {"keys": keys, "buttons": buttons},
            "released": ([{"input_type": "keyboard", "key": key, "success": True,
                           "method": "official_gga_browser_teardown"} for key in keys] +
                         [{"input_type": "mouse", "button": button, "success": True,
                           "method": "official_gga_browser_teardown"} for button in buttons])
                if executor_shutdown else [],
            "remaining_keys": [], "remaining_buttons": [],
        }, critical=True)
        trace_metrics = writer.close(timeout_s=timeout_s)
        self._persist_trace_metrics(writer, trace_metrics, persistence_status="complete")
        self._executor_shutdown_verified = False

    def _flush_screenshot_persistence(self, writer: Any | None, *, timeout_s: float) -> None:
        if not self._screenshot_persist_jobs:
            return
        deadline = time.monotonic() + max(0.0, timeout_s)
        latencies: list[float] = []
        completed_count = failed_count = 0
        for relative, job in list(self._screenshot_persist_jobs.items()):
            try:
                metrics = job["future"].result(timeout=max(0.0, deadline - time.monotonic()))
                completed_count += 1
                latencies.append(float(metrics["persistence_latency_s"]))
                if writer is not None:
                    writer.emit("evidence.screenshot_persisted", {
                        "observation_id": job["observation_id"],
                        "frame_id": job["frame_id"], "path": relative,
                        "elapsed_s": job["elapsed_s"], **metrics,
                    }, elapsed_s=job["elapsed_s"],
                        correlations={"observation_id": job["observation_id"]}, critical=True)
            except Exception as exc:
                failed_count += 1
                if writer is not None:
                    writer.emit("evidence.screenshot_persistence_failed", {
                        "observation_id": job["observation_id"],
                        "frame_id": job["frame_id"], "path": relative,
                        "error": f"{type(exc).__name__}: {exc}"[:300],
                    }, elapsed_s=job["elapsed_s"],
                        correlations={"observation_id": job["observation_id"]}, critical=True)
        if writer is not None:
            ordered = sorted(latencies)
            writer.emit("runtime.screenshot_persistence_summary", {
                "scheduled": len(self._screenshot_persist_jobs),
                "completed": completed_count, "failed": failed_count,
                "mean_persistence_latency_s": (sum(latencies) / len(latencies)
                    if latencies else None),
                "p95_persistence_latency_s": (ordered[min(len(ordered) - 1,
                    math.ceil(0.95 * len(ordered)) - 1)] if ordered else None),
            }, critical=True)
        self._screenshot_persist_jobs.clear()

    def _confirm_previous(self, obs: Any, *, action_outcome: Any = None) -> None:
        execution = self._previous_execution
        if execution is None:
            return
        last = dict(getattr(obs, "last_action", {}) or {})
        accepted = bool(last.get("ok")) and not last.get("notice")
        observation_frame = getattr(obs, "frame", None)
        if not isinstance(observation_frame, (int, float)):
            observation_frame = getattr(obs, "step_index", None)
        if isinstance(observation_frame, (int, float)):
            execution["input_confirmation_frame"] = int(observation_frame)
        if (execution.get("mode") == "lumine2" and not accepted and
                execution.get("tool") != "skip"):
            self._last_lumine_action = None
        timestamp = time.monotonic()
        tactical_selection = execution.get("tactical_selection")
        if (accepted and execution.get("tool") != "skip" and
                isinstance(tactical_selection, Mapping) and tactical_selection.get("selected") and
                execution.get("candidate_id") == tactical_selection.get("candidate_id")):
            record_dispatch = getattr(self.harness, "record_tactical_dispatch", None)
            if record_dispatch is not None:
                try:
                    record_dispatch({**dict(tactical_selection),
                        "execution_id": execution.get("execution_id"),
                        "trial_id": execution.get("candidate_trial_id")})
                except Exception as exc:
                    self._report_runtime_failure("tactical_dispatch_attribution", exc,
                        fallback="continue without tactical outcome attribution")
        if accepted and execution.get("candidate_id") and execution.get("candidate_trial_id"):
            explorer = getattr(self.harness, "explorer", self.harness)
            confirm = getattr(explorer, "confirm_physical_dispatch", None)
            if confirm is not None:
                held = dict(getattr(obs, "held", {}) or {})
                held_keys = {str(key).casefold() for key in held.get("keys", ())}
                held_buttons = {str(button).casefold() for button in held.get("buttons", ())}
                action = execution.get("canonical_action") or {}
                expected_keys = {key.casefold() for key in _action_keys(action)}
                expected_buttons = {button.casefold() for button in _action_buttons(action)}
                program_continues = bool(getattr(obs, "program_left_s", 0.0) and
                                         self._active_program is not None)
                try:
                    confirm(execution["candidate_id"], execution["candidate_trial_id"],
                            timestamp, continuing_held_input=(program_continues or
                                bool(held_keys & expected_keys) or
                                bool(held_buttons & expected_buttons)))
                except Exception as exc:
                    self._report_runtime_failure("cpu_dispatch_attribution", exc,
                        fallback="continue gameplay without candidate dispatch confirmation")
        active_program = self._active_program
        if active_program is not None:
            replaced = last.get("replaced")
            dropped = list(last.get("dropped") or ())
            if replaced or dropped:
                execution["discard_unexecuted_input_events"] = True
                self._emit_program_terminal("interrupted", str(replaced or dropped[0].get("code") or "replaced"))
            elif float(getattr(obs, "program_left_s", 0.0) or 0.0) <= 0 and accepted:
                start_frame = active_program.get("started_frame")
                duration_s = active_program.get("expected_duration_s")
                fps = active_program.get("fps")
                if (isinstance(start_frame, (int, float)) and
                        isinstance(duration_s, (int, float)) and
                        isinstance(fps, (int, float)) and float(fps) > 0):
                    # program_left_s == 0 is runtime evidence that the accepted
                    # native horizon finished. Anchor its terminal frame to the
                    # confirmed start frame and native horizon, not to when a
                    # delayed observation happened to arrive.
                    expected_frames = active_program.get("expected_duration_frames")
                    if not isinstance(expected_frames, (int, float)):
                        expected_frames = quantize_duration_frames(
                            float(duration_s) * 1000.0, float(fps))
                    confirmed_frame = int(start_frame) + int(expected_frames)
                    execution["terminated_frame"] = int(confirmed_frame)
                    execution["input_confirmation_frame"] = int(confirmed_frame)
                    execution["termination_timing_source"] = "runtime_program_horizon_confirmed"
                    active_program["terminated_frame"] = int(confirmed_frame)
                    active_program["termination_timing_source"] = "runtime_program_horizon_confirmed"
                self._emit_program_terminal("completed", "official program horizon completed")
            elif not accepted:
                execution["discard_unexecuted_input_events"] = True
                self._emit_program_terminal("failed", str(last.get("error") or last.get("notice") or
                                                            "official runtime rejected the program"))
        action_id = execution.get("gca_action_id")
        source_id = execution.get("observation_id")
        execution_events = getattr(action_outcome, "execution_events", ()) or ()
        still_running = bool(action_id and any(
            isinstance(event, Mapping) and
            str(event.get("gca_action_id") or "") == str(action_id) and
            str(event.get("state") or "").casefold() in {"scheduled", "started", "running"} and
            (not source_id or event.get("pre_action_observation_id",
                event.get("source_observation_id")) == source_id)
            for event in execution_events))
        terminal_for_previous = bool(action_id and any(
            isinstance(event, Mapping) and
            str(event.get("gca_action_id") or "") == str(action_id) and
            str(event.get("state") or "").casefold() in {
                "completed", "complete", "failed", "cancelled", "canceled",
                "interrupted", "partial", "mismatch", "horizon_exhausted"} and
            (not source_id or event.get("pre_action_observation_id",
                event.get("source_observation_id")) in (None, "", source_id))
            for event in execution_events))
        # Keep a terminal execution through the next policy invocation. A CPU
        # decision can exceed its adapter deadline after this confirmation point;
        # in that case the policy never gets to consume this observation's event.
        # A later successful dispatch replaces this record, while a no-op can
        # safely replay the same terminal event (policy completion is latched).
        if not still_running and not terminal_for_previous:
            self._previous_execution = None

    def _finalize_lumine_history(self, obs: Any, execution: Mapping[str, Any] | None) -> None:
        """Pair the preceding screenshot with the inputs confirmed by this observation."""
        frame = self._lumine_history_frame
        if not isinstance(frame, Mapping):
            return
        self._lumine_history_frame = None
        from agents.lumine2 import encode_lumine_execution_action
        last = dict(getattr(obs, "last_action", {}) or {})
        held = dict(getattr(obs, "held", {}) or {})
        execution = execution if isinstance(execution, Mapping) else {}
        accepted = bool(last.get("ok")) and not last.get("notice") and not last.get("error")
        continued = bool(execution.get("continued_program") or execution.get("program_owner"))
        actions = (execution.get("dispatched_canonical_actions") or
                   execution.get("canonical_actions") or ())
        if not actions and execution.get("canonical_action"):
            actions = [execution["canonical_action"]]
        info = dict(getattr(obs, "info", {}) or {})
        width, height = int(info.get("width") or 1280), int(info.get("height") or 720)
        confirmed_execution = {
            "accepted": accepted,
            "continued": continued,
            "actions": [dict(action) for action in actions if isinstance(action, Mapping)],
            "held_state": {key: value for key, value in held.items()
                           if key in {"keys", "buttons", "pointer"}},
            "last_action": {key: last[key] for key in ("ok", "notice", "error", "frame")
                            if key in last},
        }
        try:
            width, height = _frame_image(bytes(frame["image"]))
            action = encode_lumine_execution_action(actions, held_state=held,
                accepted=accepted, continued=continued,
                viewport=(int(info.get("width") or width), int(info.get("height") or height)),
                screenshot_size=(width, height))
        except Exception as exc:
            self._report_runtime_failure("lumine_execution_history_encoding", exc,
                fallback="retain confirmed execution facts and omit this unencodable entry")
            self._lumine_execution_history.append({
                "observation_index": int(frame["observation_index"]),
                "executed_action": None,
                "image_bytes": bytes(frame["image"]),
                "confirmed_execution": confirmed_execution,
                "encoding_error": {"type": type(exc).__name__, "message": str(exc)[:300]},
            })
            return
        self._lumine_execution_history.append({
            "observation_index": int(frame["observation_index"]),
            "executed_action": action,
            "image_bytes": bytes(frame["image"]),
            "confirmed_execution": confirmed_execution,
        })

    def _prune_lumine_execution_history(self) -> None:
        trace = getattr(self.harness, "last_trace", {})
        if not isinstance(trace, Mapping) or trace.get("lumine_server_episode_id") != self.episode_id:
            return
        acknowledged = {int(index) for field in (
                "lumine_server_confirmed_execution_indices",
                "lumine_server_acknowledged_execution_indices")
            for index in trace.get(field, ()) if type(index) is int}
        if acknowledged:
            self._lumine_execution_history[:] = [entry for entry in
                self._lumine_execution_history if entry.get("observation_index") not in acknowledged]

    def _retain_lumine_history_frame(self, observation: Any, observation_index: int) -> None:
        image = getattr(observation, "image_bytes", None)
        if image is None:
            image = bytes(getattr(observation, "image"))
        self._lumine_history_frame = {"observation_index": observation_index,
                                     "image": bytes(image)}

    def _finalize_gamescaling_history(self, obs: Any,
                                      execution: Mapping[str, Any] | None) -> None:
        """Pair a prior source screenshot only with confirmed physical inputs."""
        frame = self._gamescaling_history_frame
        self._gamescaling_history_frame = None
        if not isinstance(frame, Mapping):
            return
        last = dict(getattr(obs, "last_action", {}) or {})
        held = dict(getattr(obs, "held", {}) or {})
        execution = execution if isinstance(execution, Mapping) else {}
        accepted = bool(last.get("ok")) and not last.get("notice") and not last.get("error")
        continued = bool(execution.get("continued_program") or execution.get("program_owner"))
        actions = (execution.get("dispatched_canonical_actions") or
                   execution.get("canonical_actions") or ())
        if not actions and execution.get("canonical_action"):
            actions = [execution["canonical_action"]]
        info = dict(getattr(obs, "info", {}) or {})
        viewport = (int(info.get("width") or 1280), int(info.get("height") or 720))
        encoding_error = None
        try:
            image_width, image_height = _frame_image(bytes(frame["image_bytes"]))
            viewport = (int(info.get("width") or image_width), int(
                info.get("height") or image_height)
                )
            from agents.gamescaling import encode_gamescaling_execution_windows
            encoded_windows = encode_gamescaling_execution_windows(
                [dict(action) for action in actions if isinstance(action, Mapping)],
                held_state=held, accepted=accepted, continued=continued,
                viewport=viewport)
        except (ValueError, TypeError, OSError) as exc:
            self._report_runtime_failure("gamescaling_history_encoding", exc,
                fallback="retain execution evidence without injecting a fabricated action")
            encoded_windows = []
            encoding_error = {"type": type(exc).__name__, "message": str(exc)[:300]}
        confirmed = accepted or continued or bool(held.get("keys") or held.get("buttons"))
        if not confirmed:
            encoded_windows = ["<|action_start|>0 0 0 ; ; ; ; ; ;<|action_end>"]
        for encoded in encoded_windows:
            if encoded is None:
                encoding_error = encoding_error or {
                    "type": "UnsupportedInput", "message":
                    "this execution window contained no GameScaling-representable input"}
                continue
            self._gamescaling_execution_history.append({
                "observation_index": int(frame["observation_index"]),
                "image_bytes": bytes(frame["image_bytes"]),
                "executed_action": encoded,
                "confirmed": confirmed,
            })
        if encoding_error is not None:
            if not self._gamescaling_execution_history or self._gamescaling_execution_history[-1].get(
                    "observation_index") != int(frame["observation_index"]):
                self._gamescaling_execution_history.append({
                    "observation_index": int(frame["observation_index"]),
                    "image_bytes": bytes(frame["image_bytes"]), "executed_action": None,
                    "confirmed": confirmed})
            self._gamescaling_execution_history[-1]["encoding_error"] = encoding_error
            self._gamescaling_execution_history[-1]["confirmed_execution"] = {
                "accepted": accepted, "continued": continued,
                "actions": [dict(action) for action in actions if isinstance(action, Mapping)],
                "held_state": {key: value for key, value in held.items()
                               if key in {"keys", "buttons", "pointer"}},
            }
        self._gamescaling_execution_history[:] = self._gamescaling_execution_history[-64:]

    def _retain_gamescaling_history_frame(self, observation: Any,
                                          observation_index: int) -> None:
        image = getattr(observation, "image_bytes", None)
        if image is None:
            image = bytes(getattr(observation, "image"))
        self._gamescaling_history_frame = {
            "observation_index": observation_index, "image_bytes": bytes(image)}

    def _emit_program_terminal(self, state: str, reason: str) -> None:
        if self._active_program is None:
            return
        record = {**self._active_program, "state": state, "reason": reason}
        if isinstance(record.get("terminated_frame"), (int, float)):
            record["termination_timing_source"] = record.get(
                "termination_timing_source") or "runtime_program_terminal_frame"
        if isinstance(record.get("terminated_at_monotonic_s"), (int, float)):
            record["terminated_at_monotonic_s"] = float(record["terminated_at_monotonic_s"])
        if self._trace is not None:
            trace_record = {key: value for key, value in record.items()
                            if key not in {"confirmed_action_indexes", "input_event_state"}}
            self._trace.emit("action.execution", trace_record,
                correlations={"execution_id": record.get("execution_id"),
                              "proposal_id": record.get("proposal_id")}, critical=True)
        self._active_program = None

    def _terminalize_program_at_episode_end(self) -> None:
        """Close any native program that cannot receive another observation."""
        program = self._active_program
        if not isinstance(program, Mapping):
            return
        reason = "episode ended before program completion"
        self._emit_program_terminal("interrupted", reason)
        if self._trace is None:
            return
        input_state = program.get("input_event_state")
        confirmed = (input_state.get("confirmed", ())
            if isinstance(input_state, Mapping) else ())
        event = {"execution_id": program.get("execution_id"),
            "gca_action_id": program.get("gca_action_id"),
            "script_execution_id": program.get("script_execution_id"),
            "script_step_index": program.get("script_step_index"),
            "script_id": program.get("script_id"),
            "request_id": program.get("request_id"),
            "proposal_id": program.get("proposal_id"),
            "controller_id": program.get("controller_id"),
            "pre_action_observation_id": program.get("source_observation_id"),
            "source_observation_id": program.get("source_observation_id"),
            "state": "interrupted", "actual_input": bool(confirmed),
            "physical_dispatch_ids": sorted(str(value) for value in confirmed),
            "action_purpose": program.get("action_purpose"),
            "lifecycle_state": program.get("lifecycle_state"), "error": reason}
        self._trace.emit("action.execution_feedback", event,
            correlations={key: event[key] for key in ("execution_id", "gca_action_id",
                "pre_action_observation_id") if event.get(key)}, critical=True)

    async def _decide(self, observation: HarnessObservation) -> Any:
        decide = getattr(self.harness, "decide", None)
        if decide is not None:
            return await decide(observation)
        return await self.harness.step(observation)

    def _emit_decision_timing(self, *, observation_id: str | None,
                              latency_s: float | None, status: str,
                              started_monotonic_s: float | None = None) -> None:
        writer = self._trace
        if writer is None:
            return
        last_trace = getattr(self.harness, "last_trace", {})
        phases = last_trace.get("decision_phase_latency_s") or {}
        measured_phase_s = sum(float(value) for name, value in phases.items()
            if name != "hybrid_total" and isinstance(value, (int, float)))
        unattributed_latency_s = (max(0.0, latency_s - measured_phase_s)
            if latency_s is not None else None)
        writer.emit("runtime.decision_timing", {
            "observation_id": observation_id,
            "status": status,
            "decision_latency_s": latency_s,
            "decision_phase_latency_s": dict(last_trace.get("decision_phase_latency_s") or {}),
            "decision_phase_monotonic_s": dict(last_trace.get("decision_phase_monotonic_s") or {}),
            "cpu_internal_stage_latency_s": dict(last_trace.get("cpu_internal_stage_latency_s") or {}),
            "decision_started_monotonic_s": started_monotonic_s,
            "unattributed_latency_s": unattributed_latency_s,
            "lumine_mode": last_trace.get("lumine_mode"),
            "lumine_http_latency_s": last_trace.get("lumine_http_latency_s"),
            "lumine_total_latency_s": last_trace.get("lumine_total_latency_s"),
        }, correlations={"observation_id": observation_id} if observation_id else {},
           critical=False)
        if getattr(self.harness, "controller_id", None) in {"lumine2", "lumine2-cpu"}:
            metrics = getattr(self.harness, "metrics", {})
            attempts = metrics.get("inference_events", ()) if isinstance(metrics, Mapping) else ()
            attempt = next((item for item in reversed(attempts)
                            if item.get("observation_id") == observation_id), None)
            if attempt:
                writer.emit("lumine.inference_attempt", dict(attempt),
                    correlations={"observation_id": observation_id} if observation_id else {},
                    critical=True)

    def _emit_cpu_pipeline_timing(self, *, observation_id: str | None,
                                  started_monotonic_s: float,
                                  status: str) -> None:
        """Record wall time from raw GGA observation entry through action return."""
        emit = getattr(self.harness, "_emit_debug_event", None)
        if not callable(emit):
            return
        try:
            emit("gcav4.cpu_pipeline_timing", {
                "elapsed_ms": max(0.0, (time.monotonic() - started_monotonic_s) * 1000.0),
                "status": status,
                "timed_out": status.startswith("timed_out") or status == "deadline_expired",
                "decision_deadline_ms": self.decision_timeout_s * 1000.0,
                "timing_scope": "gga_observation_entry_to_action_return",
                "source_observation_id": observation_id,
            }, observation_id=observation_id)
        except Exception:
            pass

    def _emit_agent_decision_event(self, observation: Any, action: Any,
                                   execution: Mapping[str, Any], *,
                                   mode: str, latency_s: float | None,
                                   decision: Any = None,
                                   runtime_started: float | None = None) -> None:
        if self._trace is None:
            return
        screenshot_ref = getattr(self, "_current_screenshot_ref", None)
        hybrid_trace = _hybrid_decision_trace(self.harness, observation, screenshot_ref)
        lifecycle = hybrid_trace.get("lifecycle")
        observation_id = (getattr(observation, "observation_id", None) or
                          execution.get("observation_id"))
        lifecycle_state = (lifecycle.get("state") if isinstance(lifecycle, Mapping)
                           else None)
        decision_metadata = dict(getattr(decision, "provider_metadata", {}) or {})
        lifecycle_state = (lifecycle_state or execution.get("lifecycle_state") or
            decision_metadata.get("lifecycle_state"))
        lifecycle_state = lifecycle_state or "unknown"
        action_purpose = (execution.get("action_purpose") or
            decision_metadata.get("action_purpose"))
        owner = (hybrid_trace.get("execution_lifecycle_owner") or
                 execution.get("controller_id") or mode)
        elapsed = getattr(observation, "t", getattr(observation, "elapsed_s", None))
        held = dict(getattr(observation, "held", {}) or {})
        held_state_confirmed = (all(name in held and isinstance(held.get(name),
            (list, tuple, set, frozenset)) for name in ("keys", "buttons")))
        self._trace.emit("agent.decision", {
            "observation_id": observation_id,
            "execution_id": execution.get("execution_id"),
            "decision_latency_s": latency_s,
            "inference_latency_s": getattr(decision, "inference_latency_s", None),
            "provider_metadata": decision_metadata,
            "runtime_step_latency_s": (time.perf_counter() - runtime_started
                if runtime_started is not None else None),
            "selected_execution_mode": mode,
            "action": {"tool": action.tool, "params": action.params},
            "controller_id": execution.get("controller_id"),
            "execution_lifecycle_owner": owner,
            "lifecycle_state": lifecycle_state,
            "action_purpose": action_purpose,
            "held_state": {key: value for key, value in held.items()
                if key in {"keys", "buttons", "pointer"}},
            "held_state_confirmed": held_state_confirmed,
            "candidate_id": execution.get("candidate_id"),
            "request_id": execution.get("request_id"),
            "proposal_id": execution.get("proposal_id"),
            "proposal_source_observation_id":execution.get(
                "proposal_source_observation_id"),
            "proposal_source_capture_monotonic_s":execution.get(
                "proposal_source_capture_monotonic_s"),
            "inference_started_monotonic_s":execution.get(
                "inference_started_monotonic_s"),
            "inference_completed_monotonic_s":execution.get(
                "inference_completed_monotonic_s"),
            "arbitration_observation_id":execution.get("arbitration_observation_id"),
            "arbitration_monotonic_s":execution.get("arbitration_monotonic_s"),
            "source_frame_id": getattr(observation, "frame_number",
                getattr(observation, "frame", None)),
            "screenshot_ref": screenshot_ref,
            "screenshot_available": bool(getattr(observation, "screenshot_path", None) or
                getattr(observation, "image_bytes", None) or getattr(observation, "image", None)),
            "note": str(getattr(decision, "note", "") or
                execution.get("fallback_reason") or
                ("decision pending CPU fallback" if execution.get("pending_fallback") else ""))[:300],
            "hybrid": hybrid_trace,
        }, elapsed_s=elapsed,
            correlations={key: value for key, value in {
                "observation_id": observation_id,
                "execution_id": execution.get("execution_id"),
                "request_id": execution.get("request_id"),
                "proposal_id": execution.get("proposal_id"),
            }.items() if value})

    def _pending_cpu_fallback(self, obs: Any, tools: Any) -> Any | None:
        """Repeat the last single CPU action while a slow decision is finishing."""
        previous = self._previous_execution
        if self._active_program is not None:
            return None
        previous = previous if isinstance(previous, dict) else {}
        cpu_lifecycle_owner = (bool(getattr(self.harness, "cpu_lifecycle_enabled", False)) and
            bool(getattr(self.harness, "cpu_owner_active", False)))
        actions = previous.get("canonical_actions") or ()
        if not actions and previous.get("canonical_action"):
            actions = (previous["canonical_action"],)
        if previous.get("mode") == "cpu" and len(actions) == 1:
            action = dict(actions[0])
        elif cpu_lifecycle_owner:
            # During startup/uncertain lifecycle ownership, a slow monitor must
            # not fall back to a Lumine action or leave prior gameplay inputs held.
            action = {"action": "wait", "duration": .2, "release_inputs": True}
        else:
            return None
        if action.get("action") not in {"press_key", "set_keys", "press_keys", "click",
                                       "click_hold", "mouse_move", "wait"}:
            return None
        # Maintain a short CPU control pulse. The official runtime remains the
        # only authority that dispatches it and clears held inputs.
        if isinstance(action.get("duration"), (int, float)):
            action["duration"] = min(.2, max(.05, float(action["duration"])))
        provider_metadata = previous.get("provider_metadata")
        if isinstance(provider_metadata, Mapping):
            if (provider_metadata.get("action_purpose") == "lifecycle" and
                    "gcav4_control_permissions" in provider_metadata and _action_buttons(action)):
                return None
            _validate_v4_action_permissions([action], provider_metadata)
        info = dict(getattr(obs, "info", None) or getattr(obs, "public_info", None) or {})
        if info.get("width") and info.get("height"):
            width, height = int(info["width"]), int(info["height"])
        elif getattr(obs, "screenshot_path", None) is not None:
            width, height = _frame_image(Path(obs.screenshot_path).read_bytes())
        else:
            width, height = 1280, 720
        observation_id = f"{self.episode_id}:{getattr(obs, 'frame', 0)}"
        meta = {"source": "gca", "owner": "cpu", "reason": "decision_pending_cpu_fallback",
                "observation_id": observation_id}
        action_purpose = previous.get("action_purpose")
        lifecycle_state = previous.get("lifecycle_state")
        if action_purpose is not None:
            meta["action_purpose"] = action_purpose
        if lifecycle_state is not None:
            meta["lifecycle_state"] = lifecycle_state
        if isinstance(provider_metadata, Mapping):
            meta["provider_metadata"] = dict(provider_metadata)
        fallback = canonical_actions_to_gga([action], runtime=self.runtime,
            width=width, height=height, meta=meta)
        allowed = {str(getattr(item, "name", "")) for item in tools or ()}
        if allowed and fallback.tool not in allowed:
            return None
        self._previous_execution = {
            "tool": fallback.tool, "canonical_action": action,
            "canonical_actions": [action], "execution_id": uuid.uuid4().hex,
            "controller_id": (previous.get("controller_id") if previous.get("mode") == "cpu"
                else "lumine2-cpu-lifecycle"),
            "candidate_id": previous.get("candidate_id"),
            "candidate_trial_id": previous.get("candidate_trial_id"),
            "candidate_context_key": previous.get("candidate_context_key"),
            "observation_id": observation_id, "submitted_at_monotonic_s": time.monotonic(),
            "mode": "cpu", "scene_id": None, "pending_fallback": True,
            "action_purpose": action_purpose, "lifecycle_state": lifecycle_state,
            "gcav4_control_permissions": previous.get("gcav4_control_permissions"),
            "provider_metadata": dict(provider_metadata)
                if isinstance(provider_metadata, Mapping) else {},
        }
        return fallback

    @staticmethod
    def _lumine_late_result_allowed(latency_s: float) -> bool:
        return 0.0 <= float(latency_s) < _LUMINE_LATE_RESULT_WINDOW_S

    @staticmethod
    def _lumine_late_state_unchanged(state: Mapping[str, Any] | None, *,
                                     game_id: str, scene_generation: int,
                                     last_action: Mapping[str, Any] | None) -> bool:
        """Allow a late chunk only while the public scene/input state is stable."""
        if not isinstance(state, Mapping):
            return False
        if state.get("game_id") != game_id or state.get("scene_generation") != scene_generation:
            return False
        last = dict(last_action or {})
        return not bool(last.get("dropped") or last.get("notice") or last.get("error"))

    def _is_lumine2_controller(self) -> bool:
        return (getattr(getattr(self, "harness", None), "controller_id", None) in
                {"lumine2", "lumine2-cpu"} or
                str(getattr(self, "config", {}).get("agent_kind", "")) in
                {"lumine2", "lumine2-cpu"})

    def _is_gamescaling_controller(self) -> bool:
        return (getattr(getattr(self, "harness", None), "controller_id", None) ==
                "gamescaling" or str(getattr(self, "config", {}).get("agent_kind", "")) ==
                "gamescaling" or str(getattr(self, "config", {}).get("agent_kind", "")) ==
                "gcastarter")

    def _is_lumine2_cpu_controller(self) -> bool:
        harness = getattr(self, "harness", None)
        return (getattr(harness, "controller_id", None) ==
                "lumine2-cpu" or bool(getattr(harness, "cpu_lifecycle_enabled", False)) or
                str(getattr(self, "config", {}).get("agent_kind", "")) ==
                "lumine2-cpu")

    def _pending_lumine_fallback(self, obs: Any, tools: Any) -> Any | None:
        """Hold the last validated Lumine state for one native 200 ms chunk."""
        state = dict(self._last_lumine_action or {})
        steps = list(state.get("steps") or ())
        if steps:
            last_step = dict(steps[-1])
            last_step["duration_ms"] = round(_LUMINE_NATIVE_CHUNK_S * 1000)
        else:
            last_step = {"keys": [], "buttons": [],
                         "duration_ms": round(_LUMINE_NATIVE_CHUNK_S * 1000)}
        action = {"action": "lumine_chunk", "steps": [last_step],
                  "release_at_end": False}
        info = dict(getattr(obs, "info", None) or getattr(obs, "public_info", None) or {})
        if info.get("width") and info.get("height"):
            width, height = int(info["width"]), int(info["height"])
        elif getattr(obs, "screenshot_path", None) is not None:
            width, height = _frame_image(Path(obs.screenshot_path).read_bytes())
        else:
            width, height = 1280, 720
        observation_id = f"{self.episode_id}:{getattr(obs, 'frame', 0)}"
        meta = {"source": "gca", "owner": "lumine2",
                "reason": "lumine_decision_pending_state_hold",
                "observation_id": observation_id,
                "native_chunk_duration_ms": round(_LUMINE_NATIVE_CHUNK_S * 1000)}
        fallback = canonical_actions_to_gga([action], runtime=self.runtime,
            width=width, height=height, meta=meta)
        allowed = {str(getattr(item, "name", "")) for item in tools or ()}
        if allowed and fallback.tool not in allowed:
            return None
        self._previous_execution = {
            "tool": fallback.tool, "canonical_action": action,
            "canonical_actions": [action], "execution_id": uuid.uuid4().hex,
            "controller_id": "lumine2", "observation_id": observation_id,
            "submitted_at_monotonic_s": time.monotonic(), "mode": "lumine2",
            "scene_id": None, "pending_fallback": True,
        }
        if getattr(self, "_trace", None) is not None:
            self._trace.emit("runtime.lumine_fallback", {
                "action": action, "reason": meta["reason"],
                "native_chunk_duration_ms": meta["native_chunk_duration_ms"],
                "state_source": "last_validated_lumine_action" if steps else "neutral",
            }, correlations={"observation_id": observation_id}, critical=False)
        return fallback

    def _program_for(self, proposal: Any, observation: HarnessObservation
                     ) -> tuple[list[dict[str, Any]], str, Any | None]:
        macro_proposal = getattr(proposal, "macro_proposal", None)
        if macro_proposal is not None and getattr(macro_proposal, "action_program", None) is not None:
            valid = True
            validator = getattr(macro_proposal, "is_action_program_valid_for", None)
            if validator is not None:
                valid = bool(validator(observation, time.monotonic()))
            if valid:
                return [dict(action) for action in macro_proposal.action_program.actions], "macro", macro_proposal
        decision = getattr(proposal, "decision", proposal)
        actions = list(getattr(getattr(decision, "plan", None), "actions", ()) or ())
        mode = "cpu"
        if getattr(decision, "immediate_action", None):
            actions = [dict(decision.immediate_action)]
            mode = "immediate"
        if getattr(proposal, "controller_id", None) in {"lumine2", "gamescaling", "codex_app_server", "qwen"}:
            mode = str(proposal.controller_id)
        return [dict(action) for action in actions], mode, None

    def _should_continue_program(self, proposal: Any, macro_proposal: Any | None) -> bool:
        if self._active_program is None:
            return False
        if getattr(proposal, "controller_id", None) in {"lumine2", "gamescaling", "codex_app_server", "qwen"}:
            return False
        decision = getattr(proposal, "decision", proposal)
        urgent = bool(getattr(proposal, "release_inputs", False)) or "visual lifecycle" in str(
            getattr(decision, "note", "")).lower()
        if macro_proposal is not None or urgent:
            return False
        return True

    def _tool_action(self, actions: list[dict[str, Any]], *, observation: HarnessObservation,
                     proposal: Any, mode: str, macro_proposal: Any | None,
                     tools: Any) -> tuple[Any, dict[str, Any]]:
        info = observation.public_info or {}
        width, height = int(info["width"]), int(info["height"])
        protocol = self.runtime.protocol
        decision = getattr(proposal, "decision", proposal)
        if self._should_continue_program(proposal, macro_proposal):
            action = protocol.Action("skip", {}, {"source": "gca", "owner": self._active_program.get("owner")})
            return action, {"tool": "skip", "canonical_action": None,
                            "canonical_actions": list(self._active_program.get("actions", ())),
                            "execution_id": self._active_program.get("execution_id"),
                            "script_execution_id": self._active_program.get("script_execution_id"),
                            "script_step_index": self._active_program.get("script_step_index"),
                            "script_id": self._active_program.get("script_id"),
                            "program_owner": self._active_program.get("owner"),
                            "continued_program": True,
                            "controller_id": self._active_program.get("controller_id"),
                            "candidate_id": self._active_program.get("candidate_id"),
                            "request_id": self._active_program.get("request_id"),
                            "proposal_id": self._active_program.get("proposal_id"),
                            "candidate_trial_id": self._active_program.get("candidate_trial_id"),
                            "observation_id": self._active_program.get("source_observation_id"),
                            "scene_id": observation.scene_id,
                            "started_frame": self._active_program.get("started_frame"),
                            "start_frame_confirmed": self._active_program.get(
                                "start_frame_confirmed", False),
                            "start_frame_timing_source": self._active_program.get(
                                "start_frame_timing_source"),
                            "expected_duration_s": self._active_program.get("expected_duration_s"),
                            "fps": self._active_program.get("fps"),
                            "input_event_state": self._active_program.setdefault(
                                "input_event_state", {"confirmed": set(), "pending": {}}),
                            "submitted_at_monotonic_s": self._active_program.get("started_at_monotonic_s"),
                            "mode": self._active_program.get("mode"),
                            "confirmed_action_indexes": self._active_program.setdefault(
                                "confirmed_action_indexes", set())}

        release_inputs = bool(getattr(proposal, "release_inputs", False))
        if not actions and release_inputs:
            actions = [{"action": "wait", "duration": 0.2, "release_inputs": True}]
        meta = {"source": "gca", "owner": mode,
                "observation_id": observation.observation_id}
        request_id = getattr(proposal, "request_id", None)
        proposal_id = getattr(proposal, "proposal_id", None)
        if request_id:
            meta["request_id"] = str(request_id)
        if proposal_id:
            meta["proposal_id"] = str(proposal_id)
        if isinstance(getattr(decision, "usage", None), Mapping):
            meta["model_usage"] = dict(decision.usage)
        inference_latency = getattr(decision, "inference_latency_s", None)
        if isinstance(inference_latency, (int, float)):
            meta["inference_latency_s"] = float(inference_latency)
        provider_metadata = getattr(decision, "provider_metadata", None)
        if isinstance(provider_metadata, Mapping):
            meta["provider_metadata"] = dict(provider_metadata)
        provider_meta = provider_metadata if isinstance(provider_metadata, Mapping) else {}
        _validate_v4_action_permissions(actions, provider_meta)
        action_purpose = provider_meta.get("action_purpose")
        lifecycle_state = provider_meta.get("lifecycle_state")
        if action_purpose is not None:
            meta["action_purpose"] = str(action_purpose)
        if lifecycle_state is not None:
            meta["lifecycle_state"] = str(lifecycle_state)
        gca_action_id = provider_meta.get("gca_action_id")
        request_id = request_id or provider_meta.get("script_request_id")
        script_execution_id = provider_meta.get("script_execution_id")
        script_step_index = provider_meta.get("script_step_index")
        script_id = provider_meta.get("script_id")
        if macro_proposal is not None:
            meta["proposal_id"] = str(getattr(macro_proposal, "proposal_id", ""))
        if not actions:
            active_program = self._active_program
            if active_program is not None:
                # A no-op decision does not replace an already-running native
                # sequence. Keep its execution and policy IDs so the terminal
                # observation can resolve the original action rather than an
                # unrelated synthetic skip.
                return protocol.Action("skip", {}, meta), {
                    "tool": "skip", "canonical_action": None, "canonical_actions": [],
                    "execution_id": active_program.get("execution_id"),
                    "gca_action_id": active_program.get("gca_action_id"),
                    "program_owner": active_program.get("owner"),
                    "continued_program": True,
                    "script_execution_id": active_program.get("script_execution_id"),
                    "script_step_index": active_program.get("script_step_index"),
                    "script_id": active_program.get("script_id"),
                    "controller_id": active_program.get("controller_id"),
                    "action_purpose": active_program.get("action_purpose"),
                    "lifecycle_state": active_program.get("lifecycle_state"),
                    "request_id": active_program.get("request_id"),
                    "proposal_id": active_program.get("proposal_id"),
                    "mode": active_program.get("mode"),
                    "observation_id": active_program.get("source_observation_id"),
                    "fps": active_program.get("fps")}
            previous_execution = getattr(self, "_previous_execution", None)
            previous_action_id = (previous_execution.get("gca_action_id")
                if isinstance(previous_execution, Mapping) else None)
            previous_source_id = (previous_execution.get("observation_id")
                if isinstance(previous_execution, Mapping) else None)
            outcome = getattr(observation, "action_outcome", None)
            running_events = getattr(outcome, "execution_events", ()) or ()
            if previous_action_id and any(
                    isinstance(event, Mapping) and
                    str(event.get("gca_action_id") or "") == str(previous_action_id) and
                    str(event.get("state") or "").casefold() in {
                        "scheduled", "started", "running"} and
                    (not previous_source_id or event.get("pre_action_observation_id",
                        event.get("source_observation_id")) == previous_source_id)
                    for event in running_events):
                # A one-shot tool can span several observations. Keep its
                # identity on no-op decisions until the adapter reports the
                # matching terminal event, just as we do for native programs.
                continued_execution = dict(previous_execution)
                continued_execution["continued_program"] = True
                owner = continued_execution.get("controller_id") or mode
                action = protocol.Action("skip", {}, {"source": "gca",
                    "owner": owner})
                return action, continued_execution
            return protocol.Action("skip", {}, meta), {"tool": "skip", "canonical_action": None}
        previous_execution = getattr(self, "_previous_execution", None)
        if not isinstance(previous_execution, Mapping):
            previous_execution = {}
        previous_owner = str(previous_execution.get("controller_id") or "")
        next_owner = str(getattr(proposal, "controller_id", None) or mode)
        previous_family = "model" if previous_owner in {"lumine2", "gamescaling", "codex_app_server", "qwen"} else (
            "cpu" if previous_owner.startswith(("lumine2-cpu", "cpu")) else "")
        next_family = "model" if next_owner in {"lumine2", "gamescaling", "codex_app_server", "qwen"} else (
            "cpu" if next_owner.startswith(("lumine2-cpu", "cpu")) else "")
        owner_transfer = bool(previous_family and next_family and previous_family != next_family)
        deferred_wheel_action = False
        dispatched_actions = list(actions)
        if owner_transfer and actions:
            deferred_wheel_action = any(
                item.get("action") == "scroll" or
                item.get("action") in {"lumine_chunk", "gamescaling_chunk"} and any(
                    int(step.get("wheel", 0)) for step in item.get("steps", ()))
                for item in actions)
            if deferred_wheel_action:
                # Wheel is a standalone GGA tool, so release held input on this
                # frame and request a fresh Lumine action from the next image.
                dispatched_actions = [{"action": "wait", "duration_ms": 1,
                                       "release_inputs": True}]
            else:
                # GGA sequence steps express the complete held-input set. A
                # zero-frame neutral step releases the previous owner's inputs.
                dispatched_actions.insert(0, {"action": "wait", "duration_ms": 0,
                                               "release_inputs": True})
        tool_action = canonical_actions_to_gga(dispatched_actions, runtime=self.runtime,
            width=width, height=height, meta=meta)
        allowed = {str(getattr(item, "name", "")) for item in tools or ()}
        if allowed and tool_action.tool not in allowed:
            raise ValueError(f"official tool {tool_action.tool!r} was not supplied for this observation")
        program_owner = None
        execution_id = uuid.uuid4().hex
        if tool_action.tool == "sequence":
            program_owner = f"{mode}:{execution_id}"
            program_fps = float(info.get("fps") or 20)
            raw_program_duration_ms = sum(float(step.get("duration_ms", 0) or 0)
                for step in tool_action.params.get("steps", ())
                if isinstance(step, Mapping))
            expected_duration_frames = quantize_duration_frames(
                raw_program_duration_ms, program_fps)
            self._active_program = {
                "execution_id": execution_id,
                "gca_action_id": str(gca_action_id) if gca_action_id else None,
                "script_execution_id": script_execution_id,
                "script_step_index": script_step_index,
                "script_id": script_id,
                "owner": program_owner,
                "proposal_id": getattr(macro_proposal, "proposal_id", None),
                "macro_id": getattr(macro_proposal, "macro_id", None),
                "started_at_monotonic_s": time.monotonic(),
                "started_frame": int(getattr(observation, "step_index", 0) or 0),
                "start_frame_confirmed": False,
                "start_frame_timing_source": "submission_observation",
                "source_observation_id": observation.observation_id,
                "expected_duration_frames": expected_duration_frames,
                "expected_duration_s": expected_duration_frames / max(1.0, program_fps),
                "fps": program_fps,
                "input_event_state": {"confirmed": set(), "pending": {}},
                "frame_duration_ms": 1000.0 / max(1.0, program_fps),
                "actions": [dict(item) for item in actions],
                "controller_id": getattr(proposal, "controller_id", None) or
                    getattr(self.harness, "controller_id", mode),
                "action_purpose": action_purpose,
                "lifecycle_state": lifecycle_state,
                "candidate_id": getattr(proposal, "candidate_id", None),
                "candidate_trial_id": getattr(proposal, "candidate_trial_id", None),
                "candidate_context_key": getattr(proposal, "candidate_context_key", None),
                "request_id": request_id,
                "proposal_source_observation_id":getattr(proposal, "source_observation_id", None),
                "proposal_source_capture_monotonic_s":getattr(proposal,
                    "source_screenshot_capture_monotonic_s", None),
                "inference_started_monotonic_s":getattr(proposal,
                    "inference_started_monotonic_s", None),
                "inference_completed_monotonic_s":getattr(proposal,
                    "inference_completed_monotonic_s", None),
                "arbitration_observation_id":getattr(proposal,
                    "arbitration_observation_id", observation.observation_id),
                "arbitration_monotonic_s":getattr(proposal,
                    "arbitration_monotonic_s", None),
                "proposal_id": proposal_id,
                "mode": mode,
                "confirmed_action_indexes": set(),
            }
            if self._trace is not None:
                trace_program = {key: value for key, value in self._active_program.items()
                                 if key not in {"confirmed_action_indexes", "start_frame_confirmed",
                                                "input_event_state"}}
                self._trace.emit("action.execution", {**trace_program, "state": "started",
                    "action_count": len(actions), "actions": actions},
                    correlations={"execution_id": execution_id,
                                  **({"request_id": request_id} if request_id else {}),
                                  **({"proposal_id": self._active_program["proposal_id"]}
                                     if self._active_program["proposal_id"] else {})}, critical=True)
        candidate_id = getattr(proposal, "candidate_id", None)
        candidate_trial_id = getattr(proposal, "candidate_trial_id", None)
        record = {"tool": tool_action.tool,
                  "canonical_action": actions[0] if len(actions) == 1 else None,
                  "canonical_actions": actions,
                  "dispatched_canonical_actions": dispatched_actions,
                  "handoff_release_inserted": owner_transfer,
                  "wheel_action_deferred_for_handoff": deferred_wheel_action,
                  "execution_id": execution_id,
                  "gca_action_id": str(gca_action_id) if gca_action_id else None,
                  "script_execution_id": script_execution_id,
                  "script_step_index": script_step_index,
                  "script_id": script_id,
                  "controller_id": getattr(proposal, "controller_id", None) or
                      getattr(self.harness, "controller_id", mode),
                  "action_purpose": action_purpose,
                  "lifecycle_state": lifecycle_state,
                  "gcav4_control_permissions": provider_meta.get(
                      "gcav4_control_permissions"),
                  "provider_metadata": dict(provider_meta),
                  "candidate_id": candidate_id,
                  "candidate_trial_id": candidate_trial_id,
                  "candidate_context_key": getattr(proposal, "candidate_context_key", None),
                  "request_id": request_id,
                  "proposal_id": proposal_id,
                  "fps": float(info.get("fps") or 20),
                  "input_event_state": (self._active_program.get("input_event_state")
                      if self._active_program is not None and
                      self._active_program.get("execution_id") == execution_id else
                      {"confirmed": set(), "pending": {}}),
                  "proposal_source_observation_id":getattr(proposal, "source_observation_id", None),
                  "proposal_source_capture_monotonic_s":getattr(proposal,
                      "source_screenshot_capture_monotonic_s", None),
                  "inference_started_monotonic_s":getattr(proposal,
                      "inference_started_monotonic_s", None),
                  "inference_completed_monotonic_s":getattr(proposal,
                      "inference_completed_monotonic_s", None),
                  "arbitration_observation_id":getattr(proposal,
                      "arbitration_observation_id", observation.observation_id),
                  "arbitration_monotonic_s":getattr(proposal,
                      "arbitration_monotonic_s", None),
                  "observation_id": observation.observation_id,
                  "submitted_at_monotonic_s": time.monotonic(),
                  "submitted_frame": int(getattr(observation, "step_index", 0) or 0),
                  "started_frame": (self._active_program.get("started_frame")
                      if self._active_program else int(getattr(observation, "step_index", 0) or 0)),
                  "start_frame_confirmed": (self._active_program.get(
                      "start_frame_confirmed", False) if self._active_program else False),
                  "start_frame_timing_source": (self._active_program.get(
                      "start_frame_timing_source") if self._active_program else
                      "submission_observation"),
                  "expected_duration_s": (self._active_program.get("expected_duration_s")
                      if self._active_program else None),
                  "program_owner": program_owner,
                  "mode": mode,
                  "scene_id": observation.scene_id,
                  "fps": float(info.get("fps") or 20.0),
                  "viewport_width": width, "viewport_height": height,
                  "confirmed_action_indexes": (self._active_program.get(
                      "confirmed_action_indexes", set()) if self._active_program else set())}
        tactical = getattr(self.harness, "_tactical_trial_provenance", {})
        selection = tactical.get(str(candidate_trial_id)) if candidate_trial_id else None
        if (isinstance(selection, Mapping) and selection.get("selected") and
                selection.get("candidate_id") == candidate_id):
            record["tactical_selection"] = dict(selection)
        last_trace = getattr(self.harness, "last_trace", {})
        if isinstance(last_trace, Mapping) and candidate_id:
            influence: dict[str, Any] = {
                "execution_owner": mode,
                "cpu_candidate_id": last_trace.get("cpu_candidate_id"),
                "selected_candidate_id": candidate_id,
                "selected_trial_id": candidate_trial_id,
            }
            if isinstance(record.get("tactical_selection"), Mapping):
                tactical_selection = record["tactical_selection"]
                influence["tactical"] = {
                    key: tactical_selection.get(key) for key in (
                        "request_id", "candidate_id", "selected",
                        "changed_cpu_decision", "authority")
                    if tactical_selection.get(key) is not None}
            if last_trace.get("guidance_influenced_cpu"):
                influence["strategic"] = {
                    "proposal_id": last_trace.get("proposal_id"),
                    "candidate_id": candidate_id,
                    "action_selection_changed": bool(
                        (last_trace.get("guidance_effect") or {}).get(
                            "action_selection_changed", False)),
                }
            record["component_influence"] = influence
        model_chunk = next((item for item in actions
            if item.get("action") in {"lumine_chunk", "gamescaling_chunk"}), None)
        if mode == "lumine2" and model_chunk is not None and not deferred_wheel_action:
            # The canonical action has passed protocol validation; retain its
            # final absolute key/button state for a bounded late-decision gap.
            self._last_lumine_action = {
                "action": "lumine_chunk",
                "steps": [dict(step) for step in model_chunk.get("steps", ())],
                "release_at_end": False,
            }
        return tool_action, record

    def step(self, obs: Any, tools: Any) -> Any:
        if self._closed:
            raise RuntimeError("GGA agent adapter is closed")
        runtime_started = time.perf_counter()
        info = dict(getattr(obs, "info", {}) or {})
        game_id = str(info.get("game_id") or "unknown-game")
        if _episode_is_new(self._previous_observation, obs, self._previous_game_id, game_id):
            self._new_episode(obs, game_id)
        last_execution = self._previous_execution
        last_action = dict(getattr(obs, "last_action", {}) or {})
        active_program = getattr(self, "_active_program", None)
        if isinstance(last_execution, dict):
            _confirm_execution_start_frame(last_execution, last_action, active_program)
        lumine_mode = self._is_lumine2_controller()
        gamescaling_mode = self._is_gamescaling_controller()
        if lumine_mode:
            self._prune_lumine_execution_history()
            self._finalize_lumine_history(obs, last_execution)
        if gamescaling_mode:
            self._finalize_gamescaling_history(obs, last_execution)
        self._previous_observation, self._previous_game_id = obs, game_id
        observation_index = (self._lumine_observation_index if lumine_mode else
            self._gamescaling_observation_index if gamescaling_mode else None)
        if lumine_mode:
            self._lumine_observation_index += 1
        if gamescaling_mode:
            self._gamescaling_observation_index += 1
        execution_history = tuple(dict(item) for item in (
            self._lumine_execution_history if lumine_mode else
            self._gamescaling_execution_history if gamescaling_mode else ()))
        screenshot_root = self.screenshot_root / "observations"
        observation = observation_to_harness(obs, runtime=self.runtime,
            episode_id=str(self.episode_id), screenshot_root=screenshot_root,
            scene_id=f"{self.episode_id}:{self._scene_generation}",
            last_execution=last_execution,
            standalone_lumine=self._is_lumine2_controller(),
            gamescaling_mode=gamescaling_mode,
            cpu_visual_monitoring=self._is_lumine2_cpu_controller(),
            observation_index=observation_index,
            execution_history=execution_history)
        self._cpu_pipeline_timing_observation_id = observation.observation_id
        if lumine_mode:
            self._retain_lumine_history_frame(obs, int(observation_index))
        if gamescaling_mode:
            self._retain_gamescaling_history_frame(obs, int(observation_index))
        self._confirm_previous(obs, action_outcome=observation.action_outcome)
        self._scene_generation += bool((dict(getattr(obs, "last_action", {}) or {}).get("dropped") or ()))
        paired_post = bool(last_execution and last_execution.get("pre_action_screenshot_ref") and
            observation.action_outcome and observation.action_outcome.input_events)
        screenshot_ref = self._selected_screenshot(observation, observation.t, force=paired_post)
        self._trace_observation(observation, screenshot_ref,
            paired_execution=last_execution if paired_post else None)
        completed_pending_proposal = None
        completed_pending_started = None
        discarded_pending = None
        if self._pending_future is not None:
            if not self._pending_future.done():
                if (self._pending_kind == "decision" and
                        self._is_lumine2_cpu_controller()):
                    pending_cpu_decision = (getattr(self.harness, "decide_cpu_while_model_pending", None)
                        or getattr(self.harness, "decide_cpu_while_lumine_pending", None))
                    if pending_cpu_decision is None:
                        raise RuntimeError("CPU lifecycle policy lacks pending-inference execution")
                    monitor_future = self.loop.submit(pending_cpu_decision(observation))
                    try:
                        cpu_proposal = monitor_future.result(timeout=self.decision_timeout_s)
                    except FutureTimeout:
                        cpu_proposal = None
                    if cpu_proposal is not None:
                        completed_pending_proposal = cpu_proposal
                        completed_pending_started = time.monotonic()
                        if self._pending_lumine_state is not None:
                            self._pending_lumine_state["cpu_intervened"] = True
                    else:
                        owner_cpu = bool(getattr(self.harness, "cpu_owner_active", False))
                        fallback = (self._pending_cpu_fallback(obs, tools) if owner_cpu else
                                    self._pending_lumine_fallback(obs, tools))
                        if fallback is not None:
                            if owner_cpu and self._pending_lumine_state is not None:
                                self._pending_lumine_state["cpu_intervened"] = True
                            return fallback
                        return self._skip(f"{self._pending_kind}_pending")
                else:
                    fallback = (self._pending_lumine_fallback(obs, tools)
                        if self._pending_kind == "decision" and self._is_lumine2_controller()
                        else self._pending_cpu_fallback(obs, tools))
                    if fallback is not None:
                        if self._trace is not None:
                            self._trace.emit("runtime.decision_fallback", {
                                "observation_id": self._previous_execution.get("observation_id"),
                                "reason": "slow_decision_pending",
                                "action": self._previous_execution.get("canonical_action"),
                                "owner": "cpu",
                            }, correlations={"observation_id": self._previous_execution.get(
                                "observation_id")}, critical=False)
                        return fallback
                    return self._skip(f"{self._pending_kind}_pending")
            else:
                pending_kind = self._pending_kind
                pending_future = self._pending_future
                pending_started = self._pending_started_monotonic_s
                pending_completed = self._pending_completed_monotonic_s
                pending_observation_id = self._pending_observation_id
                try:
                    pending_result = pending_future.result()
                except Exception as exc:
                    pending_latency = ((pending_completed or time.monotonic()) - pending_started
                        if pending_started is not None else None)
                    strategic_scripts_enabled = bool(getattr(self.harness, "strategic_scripts_enabled", False))
                    timing_status = "initialization_failed" if pending_kind == "activate" else "failed_late"
                    timing_event = ("runtime.initialization_timing" if pending_kind == "activate" and strategic_scripts_enabled
                                    else "runtime.decision_timing")
                    if timing_event == "runtime.initialization_timing" and self._trace is not None:
                        self._trace.emit(timing_event, {"status": timing_status,
                            "latency_s": pending_latency, "error": f"{type(exc).__name__}: {exc}"},
                            critical=True)
                    else:
                        self._emit_decision_timing(observation_id=pending_observation_id,
                            latency_s=pending_latency,
                            status="failed_late" if pending_kind == "activate" else timing_status,
                            started_monotonic_s=pending_started)
                    self._pending_future = None
                    self._pending_kind = None
                    self._pending_started_monotonic_s = None
                    self._pending_completed_monotonic_s = None
                    self._pending_observation_id = None
                    if pending_kind == "activate":
                        if not strategic_scripts_enabled:
                            self._emit_decision_timing(observation_id=pending_observation_id,
                                latency_s=pending_latency, status="initialization_failed",
                                started_monotonic_s=pending_started)
                        raise RuntimeError(f"GGA agent initialization failed before gameplay: {exc}") from exc
                    from agents._gcastarter.ppocr_service import PPOCRServiceError
                    if isinstance(exc, PPOCRServiceError):
                        raise RuntimeError(
                            f"GGA gameplay stopped because required PP-OCR failed: {exc}") from exc
                    return self._skip(f"GCA {type(exc).__name__}: {exc}")
                pending_latency = ((pending_completed or time.monotonic()) - pending_started
                    if pending_started is not None else None)
                if pending_kind == "activate":
                    if self._trace is not None:
                        if bool(getattr(self.harness, "strategic_scripts_enabled", False)):
                            self._trace.emit("runtime.initialization_timing", {
                                "status": "completed", "latency_s": pending_latency}, critical=False)
                        else:
                            self._emit_decision_timing(observation_id=pending_observation_id,
                                latency_s=pending_latency, status="completed_late",
                                started_monotonic_s=pending_started)
                    self._gca_activated = True
                elif pending_kind == "decision":
                    expired = (pending_latency is None or
                        pending_latency > self.decision_timeout_s)
                    self._emit_decision_timing(observation_id=pending_observation_id,
                        latency_s=pending_latency,
                        status="expired" if expired else "completed",
                        started_monotonic_s=pending_started)
                    stale_after_cpu = bool((self._pending_lumine_state or {}).get("cpu_intervened"))
                    if (expired or stale_after_cpu or (self._is_lumine2_controller() and pending_latency is not None and
                            (not self._lumine_late_result_allowed(pending_latency) or
                             not self._lumine_late_state_unchanged(
                                 self._pending_lumine_state,
                                 game_id=game_id,
                                 scene_generation=self._scene_generation,
                                 last_action=getattr(obs, "last_action", None))))):
                        discard_reason = ("decision_deadline_expired" if expired else
                            "cpu_intervention_requires_latest_observation" if stale_after_cpu else
                            "late_or_state_changed")
                        discarded_pending = (pending_result, pending_observation_id,
                            pending_latency, discard_reason)
                        if self._trace is not None:
                            discarded_decision = getattr(pending_result, "decision", pending_result)
                            discarded_metadata = getattr(discarded_decision,
                                "provider_metadata", None)
                            discarded_action_id = (discarded_metadata.get("gca_action_id")
                                if isinstance(discarded_metadata, Mapping) else None)
                            self._trace.emit("runtime.decision_discarded", {
                                "latency_s": pending_latency,
                                "decision_deadline_s": self.decision_timeout_s,
                                "reason": discard_reason,
                                "gca_action_id": discarded_action_id,
                            }, correlations={"observation_id": pending_observation_id}, critical=False)
                    else:
                        completed_pending_proposal = pending_result
                        completed_pending_started = pending_started
                self._pending_future = None
                self._pending_kind = None
                self._pending_completed_monotonic_s = None
                self._pending_started_monotonic_s = None
                self._pending_observation_id = None
                self._pending_lumine_state = None

        if self._pending_kind == "activate" and self._pending_future is None:
            raise RuntimeError("GGA agent initialization did not complete")

        if completed_pending_proposal is not None:
            proposal = completed_pending_proposal
            started = completed_pending_started or time.monotonic()
            latency = time.monotonic() - started
        else:
            if discarded_pending is not None:
                discarded_proposal, discarded_observation_id, discarded_latency, discard_reason = discarded_pending
                observation = self._attach_discarded_decision_feedback(
                    observation, discarded_proposal, discarded_observation_id, discard_reason)
            started = time.monotonic()
            future = self.loop.submit(self._decide(observation))
            try:
                proposal = future.result(timeout=self.decision_timeout_s)
            except FutureTimeout:
                self._set_pending_future(future, "decision")
                self._pending_started_monotonic_s = started
                self._pending_observation_id = observation.observation_id
                if self._is_lumine2_controller():
                    self._pending_lumine_state = {
                        "game_id": game_id,
                        "scene_generation": self._scene_generation,
                    }
                if self._trace is not None:
                    self._trace.emit("runtime.decision_timeout", {
                        "observation_id": observation.observation_id,
                        "decision_budget_s": self.decision_timeout_s,
                    }, elapsed_s=observation.t,
                        correlations={"observation_id": observation.observation_id})
                self._cpu_pipeline_timing_status = "timed_out"
                if self._is_lumine2_controller():
                    fallback = (self._pending_cpu_fallback(observation, tools)
                        if self._is_lumine2_cpu_controller() and
                        bool(getattr(self.harness, "cpu_owner_active", False)) else
                        self._pending_lumine_fallback(observation, tools))
                    if fallback is not None:
                        if (self._is_lumine2_cpu_controller() and
                                bool(getattr(self.harness, "cpu_owner_active", False)) and
                                self._pending_lumine_state is not None):
                            self._pending_lumine_state["cpu_intervened"] = True
                        fallback_execution = self._previous_execution or {}
                        self._emit_agent_decision_event(observation, fallback,
                            fallback_execution, mode=str(fallback_execution.get("mode") or "cpu"),
                            latency_s=time.monotonic() - started,
                            runtime_started=runtime_started)
                        return fallback
                return self._skip("gca_decision_budget_exhausted")
            except Exception as exc:
                self._report_runtime_failure("gca_decision", exc, fallback="return skip action")
                self._emit_decision_timing(observation_id=observation.observation_id,
                    latency_s=time.monotonic() - started, status="failed",
                    started_monotonic_s=started)
                self._cpu_pipeline_timing_status = "failed"
                return self._skip(f"GCA decision failed: {type(exc).__name__}: {exc}")
            latency = time.monotonic() - started
            expired = latency > self.decision_timeout_s
            self._emit_decision_timing(observation_id=observation.observation_id,
                latency_s=latency, status="expired" if expired else "completed_within_budget",
                started_monotonic_s=started)
            if expired:
                self._cpu_pipeline_timing_status = "deadline_expired"
                reason = "decision_deadline_expired"
                decision = getattr(proposal, "decision", proposal)
                metadata = getattr(decision, "provider_metadata", None)
                action_id = (metadata.get("gca_action_id")
                    if isinstance(metadata, Mapping) else None)
                if self._trace is not None:
                    self._trace.emit("runtime.decision_discarded", {
                        "latency_s": latency,
                        "decision_deadline_s": self.decision_timeout_s,
                        "reason": reason,
                        "gca_action_id": action_id,
                    }, correlations={"observation_id": observation.observation_id}, critical=False)
                observation = self._attach_discarded_decision_feedback(
                    observation, proposal, observation.observation_id, reason)
                replacement_started = time.monotonic()
                replacement_future = self.loop.submit(self._decide(observation))
                self._set_pending_future(replacement_future, "decision")
                self._pending_started_monotonic_s = replacement_started
                self._pending_observation_id = observation.observation_id
                return self._skip("gca_decision_deadline_expired_restart_pending")
        actions, mode, macro_proposal = self._program_for(proposal, observation)
        if actions:
            self._retain_pre_action_screenshot(observation)
        try:
            action, execution = self._tool_action(actions, observation=observation,
                proposal=proposal, mode=mode, macro_proposal=macro_proposal, tools=tools)
        except Exception as exc:
            # A rejected strategic macro never blocks a valid CPU action selected
            # for this same observation.
            decision = getattr(proposal, "decision", proposal)
            fallback = list(getattr(getattr(decision, "plan", None), "actions", ()) or ())
            if actions == fallback or not fallback:
                self._report_runtime_failure("action_dispatch", exc,
                    fallback="return skip action because no CPU action was available")
                return self._skip(f"GCA action rejected: {type(exc).__name__}: {exc}")
            try:
                action, execution = self._tool_action(fallback,
                    observation=observation, proposal=proposal, mode="cpu",
                    macro_proposal=None, tools=tools)
            except Exception as fallback_exc:
                self._report_runtime_failure("action_dispatch_cpu_fallback", fallback_exc,
                    fallback="return skip action after both selected and CPU actions failed")
                return self._skip(f"macro and CPU action rejected: {type(fallback_exc).__name__}: {fallback_exc}")
            self._report_runtime_failure("action_dispatch", exc,
                fallback="execute preselected CPU action in the same decision interval")
            execution["fallback_reason"] = f"{type(exc).__name__}: {exc}"
        execution["pre_action_screenshot_ref"] = getattr(self, "_current_screenshot_ref", None)
        self._previous_execution = execution
        decision = getattr(proposal, "decision", proposal)
        self._emit_agent_decision_event(observation, action, execution, mode=mode,
            latency_s=latency, decision=decision, runtime_started=runtime_started)
        return action

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        if self._pending_future is not None:
            pending_future = self._pending_future
            try:
                pending_future.result(timeout=1.0)
            except FutureTimeout as exc:
                self._report_runtime_failure("pending_operation_shutdown", exc,
                    fallback="cancel and close adapter with bounded wait")
                if self._pending_kind in {"activate", "episode_transition"}:
                    cancellation = self.loop.submit(self._cancel_activation_and_wait())
                    try:
                        cancellation.result(timeout=_HARNESS_CLEANUP_TIMEOUT_S)
                        pending_future.result(timeout=_HARNESS_CLEANUP_TIMEOUT_S)
                    except Exception as cancel_exc:
                        if not isinstance(cancel_exc, FutureCancelled):
                            self._report_runtime_failure("activation_cancellation", cancel_exc,
                                fallback="continue adapter shutdown after cancellation attempt")
                else:
                    pending_future.cancel()
            except Exception as exc:
                self._report_runtime_failure("pending_operation_shutdown", exc,
                    fallback="continue adapter shutdown")
            self._pending_future = None
            self._pending_kind = None
        if self._gca_activated or self._gca_activation_attempted:
            future = self.loop.submit(self._close_harness())
            try:
                future.result(timeout=_HARNESS_CLEANUP_TIMEOUT_S)
            except FutureTimeout:
                if self._trace is not None:
                    self._trace.emit("runtime.agent_cleanup", {
                        "state": "timed_out",
                        "timeout_s": _HARNESS_CLEANUP_TIMEOUT_S,
                    }, critical=True)
                future.cancel()
            except Exception as exc:
                if self._trace is not None:
                    self._trace.emit("runtime.agent_cleanup", {
                        "state": "failed", "error": f"{type(exc).__name__}: {exc}"[:500],
                    }, critical=True)
            finally:
                self._gca_activated = False
                self._gca_activation_started = False
                self._gca_activation_attempted = False
        self._terminalize_program_at_episode_end()
        self._previous_execution = None
        self._executor_shutdown_verified = self.episode_id is not None
        self._close_trace()
        if self._screenshot_persist_executor is not None:
            self._screenshot_persist_executor.shutdown(wait=True, cancel_futures=False)
            self._screenshot_persist_executor = None
        self.loop.close()
        self._screenshot_temp.cleanup()

    def terminalize_pending_inference(self) -> None:
        """Persist terminal outcomes before the official worker's short SIGTERM grace ends."""
        harness = self.harness
        if harness is None:
            return
        metrics = getattr(harness, "metrics", {})
        events = metrics.get("inference_events", ()) if isinstance(metrics, dict) else ()
        latest: dict[str, dict[str, Any]] = {}
        for event in events:
            request_id = event.get("request_id") if isinstance(event, dict) else None
            if request_id:
                latest[str(request_id)] = event
        mark = getattr(harness, "_mark_inference_cancelled", None)
        record_outcome = getattr(harness, "_record_capability_request_outcome", None)
        if callable(mark):
            for request_id, event in latest.items():
                if event.get("state") in {"scheduled", "submitted"}:
                    reason = "expected episode end: official GGA agent process exit"
                    mark(request_id, reason)
                    if callable(record_outcome):
                        record_outcome(request_id, event.get("request_type"), "cancelled", reason)
        task = getattr(harness, "_task", None)
        if task is not None and not task.done() and self.loop.loop.is_running():
            self.loop.loop.call_soon_threadsafe(task.cancel)

    async def _close_harness(self) -> None:
        try:
            await self._finish_episode()
        finally:
            close = getattr(self.harness, "close", None)
            if close is not None:
                await close()


def _load_agent_config() -> dict[str, Any]:
    path = os.environ.get("GCA_GGA_AGENT_CONFIG")
    if not path:
        return {}
    try:
        value = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"cannot load GCA GGA agent configuration {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError("GCA GGA agent configuration must be a JSON object")
    return value


def _default_decision_timeout(config: Mapping[str, Any]) -> float:
    """Use the complete 200 ms decision interval for native gameplay policies."""
    if config.get("agent_kind") in {"gcastarter", "lumine2", "lumine2-cpu"}:
        return 0.2
    return 0.15


class Agent:
    """Official GGA Agent class used by both local evaluation and Kaggle."""

    def __init__(self) -> None:
        config = _load_agent_config()
        runtime = discover_official_gga_runtime().activate()
        self.adapter = GGAAgentAdapter(runtime=runtime,
            harness_factory=lambda: _default_harness_factory(config),
            decision_timeout_s=float(config.get("decision_timeout_s",
                _default_decision_timeout(config))),
            config=config)
        atexit.register(self.close)
        self._previous_sigterm_handler = None
        self._signal_handler_installed = False
        try:
            self._previous_sigterm_handler = signal.getsignal(signal.SIGTERM)
            signal.signal(signal.SIGTERM, self._handle_sigterm)
            self._signal_handler_installed = True
        except ValueError:
            # Agent instances can be embedded from a non-main thread. The
            # gateway's normal process shutdown still triggers atexit there.
            pass

    def step(self, obs: Any, tools: Any) -> Any:
        adapter = self.adapter
        started_monotonic_s = time.monotonic()
        raw_observation_id = getattr(obs, "observation_id", None)
        if raw_observation_id is None:
            raw_observation_id = getattr(obs, "id", None)
        adapter._cpu_pipeline_timing_observation_id = (
            str(raw_observation_id) if raw_observation_id is not None else None)
        adapter._cpu_pipeline_timing_status = "action_emitted"
        try:
            return adapter.step(obs, tools)
        except BaseException:
            adapter._cpu_pipeline_timing_status = "failed"
            raise
        finally:
            adapter._emit_cpu_pipeline_timing(
                observation_id=adapter._cpu_pipeline_timing_observation_id,
                started_monotonic_s=started_monotonic_s,
                status=adapter._cpu_pipeline_timing_status)

    def _handle_sigterm(self, signum, _frame) -> None:
        # Record expected episode-end cancellation while the trace is still open.
        # The official worker's grace period is too short to await model cleanup.
        terminalize = getattr(self.adapter, "terminalize_pending_inference", None)
        if callable(terminalize):
            terminalize()
        self.adapter._executor_shutdown_verified = True
        self.adapter._close_trace(timeout_s=0.1)
        self.close()
        raise SystemExit(128 + int(signum))

    def close(self) -> None:
        self.adapter.close()
        if self._signal_handler_installed:
            with contextlib.suppress(ValueError):
                signal.signal(signal.SIGTERM, self._previous_sigterm_handler)
            self._signal_handler_installed = False


__all__ = [
    "Agent",
    "GGAAgentAdapter",
    "canonical_actions_to_gga",
    "observation_to_harness",
]
