"""Authoritative verification of GCA Starter script-step execution evidence."""
from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Any, Mapping, Sequence

from agents.runtime_quantization import quantize_duration_frames


@dataclass(frozen=True)
class ScriptExecutionRecord:
    script_id: str | None
    script_execution_id: str | None
    step_index: int
    native_execution_ids: tuple[str, ...]
    requested_inputs: dict[str, Any]
    confirmed_physical_inputs: dict[str, Any] | None
    requested_duration_ms: float
    actual_duration_ms: float | None
    actual_hold_duration_ms: float | None
    requested_duration_frames: int
    actual_duration_frames: int | None
    actual_hold_duration_frames: int | None
    status: str
    native_execution_pending: bool = False

    @property
    def confirmed(self) -> bool:
        return self.status == "completed"

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["native_execution_ids"] = list(self.native_execution_ids)
        value["confirmed"] = self.confirmed
        return value


def _coordinate_details(event: Mapping[str, Any]) -> tuple[list[float] | None, str]:
    state = event.get("physical_input_state")
    sources = [state, event, event.get("action")]
    for source in sources:
        if not isinstance(source, Mapping):
            continue
        coordinate_space = str(source.get("coordinate_space",
            event.get("coordinate_space", "pixels"))).casefold()
        x = source.get("client_x", source.get("x"))
        y = source.get("client_y", source.get("y"))
        if isinstance(x, (int, float)) and isinstance(y, (int, float)):
            return [float(x), float(y)], coordinate_space
        point = source.get("mouse_position", source.get("position"))
        if isinstance(point, (tuple, list)) and len(point) >= 2 and all(
                isinstance(item, (int, float)) for item in point[:2]):
            return [float(point[0]), float(point[1])], coordinate_space
    return None, "pixels"


def _coordinate(event: Mapping[str, Any]) -> list[float] | None:
    return _coordinate_details(event)[0]


def _button_name(value: Any) -> str:
    name = str(value or "left").casefold()
    return {"0": "left", "1": "middle", "2": "right"}.get(name, name)


def _event_key(row: Mapping[str, Any], *, dispatch: bool) -> tuple[Any, ...]:
    if dispatch:
        stable_id = row.get("physical_dispatch_id", row.get("event_id"))
        if stable_id:
            return ("dispatch", str(stable_id))
        return ("dispatch", row.get("execution_id"), row.get("event"),
            row.get("input_dispatch_game_time_s", row.get("input_dispatch_monotonic_s")),
            row.get("key"), row.get("button"), row.get("client_x", row.get("x")),
            row.get("client_y", row.get("y")))
    state = str(row.get("state") or "").casefold()
    frame = next((row.get(key) for key in ("terminated_frame", "completed_frame",
        "observed_frame", "end_frame", "frame") if row.get(key) is not None), None)
    time = row.get("terminated_at_monotonic_s", row.get("completed_at_monotonic_s",
        row.get("observed_at_monotonic_s")))
    return ("completion", row.get("execution_id"), state, frame, time)


def _frame(row: Mapping[str, Any], names: Sequence[str]) -> float | None:
    for name in names:
        value = row.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return float(value)
    return None


def _quantized_duration_ms(requested_ms: float, frame_duration_ms: float) -> float:
    fps = 1000.0 / max(float(frame_duration_ms), 1e-6)
    return quantize_duration_frames(requested_ms, fps) * 1000.0 / fps


def _native_durations(completions: Sequence[Mapping[str, Any]], frame_duration_ms: float,
                      dispatches: Sequence[Mapping[str, Any]] = ()
                      ) -> tuple[dict[str, float], dict[str, str]]:
    rows_by_id: dict[str, list[Mapping[str, Any]]] = {}
    for row in completions:
        if row.get("execution_id") is not None:
            rows_by_id.setdefault(str(row["execution_id"]), []).append(row)
    durations: dict[str, float] = {}
    states: dict[str, str] = {}
    dispatch_times: dict[str, list[float]] = {}
    dispatch_frames: dict[str, list[float]] = {}
    wheel_dispatches: set[str] = set()
    for row in dispatches:
        native_id = row.get("execution_id")
        game_time = row.get("input_dispatch_game_time_s")
        if (native_id is not None and isinstance(game_time, (int, float)) and
                row.get("input_dispatch_timestamp_uncertain") is not True):
            dispatch_times.setdefault(str(native_id), []).append(float(game_time))
        frame = _frame(row, ("input_dispatch_frame", "frame"))
        if (native_id is not None and frame is not None and
                row.get("input_dispatch_timestamp_uncertain") is not True):
            dispatch_frames.setdefault(str(native_id), []).append(frame)
        if (native_id is not None and str(row.get("event") or "").casefold() == "wheel" and
                (int(row.get("delta_y", row.get("deltaY", 0)) or 0) != 0 or
                 isinstance(row.get("physical_input_state"), Mapping) and
                 int(row["physical_input_state"].get("wheel", 0) or 0) != 0)):
            wheel_dispatches.add(str(native_id))
    for native_id, rows in rows_by_id.items():
        terminal = next((row for row in reversed(rows) if str(row.get("state") or "").casefold()
            in {"completed", "failed", "error", "interrupted", "cancelled"}), None)
        if terminal is None:
            states[native_id] = str(rows[-1].get("state") or "running").casefold()
            continue
        state = str(terminal.get("state") or "").casefold()
        states[native_id] = state
        if state != "completed":
            continue
        confirmed_start_rows = [row for row in rows
            if row.get("start_frame_confirmed") is True or
            str(row.get("start_frame_timing_source") or "").casefold() ==
                "runtime_last_action_frame"]
        start_rows = confirmed_start_rows or rows
        start = next((_frame(row, ("started_frame", "start_frame", "frame_start"))
            for row in reversed(start_rows)
            if _frame(row, ("started_frame", "start_frame", "frame_start")) is not None), None)
        end = next((_frame(row, ("terminated_frame", "completed_frame", "end_frame"))
            for row in reversed(rows) if _frame(row, (
                "terminated_frame", "completed_frame", "end_frame")) is not None), None)
        start_time = (None if confirmed_start_rows else next((row.get(
            "started_at_monotonic_s") for row in rows
            if isinstance(row.get("started_at_monotonic_s"), (int, float))), None))
        end_time = terminal.get("terminated_at_monotonic_s")
        observed_time = terminal.get("observed_at_monotonic_s")
        timing_source = terminal.get("termination_timing_source")
        timestamp_is_termination = (isinstance(end_time, (int, float)) and
            timing_source != "action_start_plus_scheduled_duration" and
            (not isinstance(observed_time, (int, float)) or
             abs(float(end_time) - float(observed_time)) > 1e-9))
        end = next((_frame(row, ("terminated_frame", "completed_frame", "end_frame"))
            for row in reversed(rows) if _frame(row, (
                "terminated_frame", "completed_frame", "end_frame")) is not None), None)
        observed_frame = terminal.get("observed_frame")
        frame_is_termination = (end is not None and
            timing_source != "action_start_plus_scheduled_duration" and
            (not isinstance(observed_frame, (int, float)) or float(end) <= float(observed_frame)))
        if (isinstance(start_time, (int, float)) and timestamp_is_termination):
            duration = max(0.0, float(end_time) - float(start_time)) * 1000.0
        elif start is not None and end is not None and frame_is_termination:
            quantum_row = next((row for row in reversed(rows)
                if _frame(row, ("terminated_frame", "completed_frame", "end_frame")) is not None), terminal)
            quantum = float(quantum_row.get("frame_duration_ms", frame_duration_ms) or frame_duration_ms)
            duration = max(0.0, end - start) * quantum
        else:
            game_times = dispatch_times.get(native_id, ())
            if len(game_times) >= 2:
                # Native completion polling includes scheduler and browser
                # latency. Physical input dispatches carry the game clock and
                # provide the interval in which the input was actually held.
                duration = max(game_times) - min(game_times)
                duration = max(0.0, duration) * 1000.0
            elif len(dispatch_frames.get(native_id, ())) >= 2:
                frames = dispatch_frames[native_id]
                duration = max(0.0, max(frames) - min(frames)) * frame_duration_ms
            elif native_id in wheel_dispatches:
                # Wheel input is a discrete native impulse. Its accepted dispatch
                # has no held interval to measure, so its verified duration is zero.
                duration = 0.0
            elif isinstance(start_time, (int, float)) and timestamp_is_termination:
                duration = max(0.0, float(end_time) - float(start_time)) * 1000.0
            else:
                continue
        durations[native_id] = duration
    return durations, states


def _matched_snapshots(dispatches: Sequence[Mapping[str, Any]], native_ids: Sequence[str]
                       ) -> list[tuple[Mapping[str, Any], dict[str, Any]]]:
    snapshots: list[tuple[Mapping[str, Any], dict[str, Any]]] = []
    current_keys: set[str] = set()
    current_buttons: set[str] = set()
    current_position = None
    current_wheel = 0
    relevant_ids = set(native_ids)
    for row in dispatches:
        if row.get("execution_id") is not None and relevant_ids and str(row["execution_id"]) not in relevant_ids:
            continue
        state = row.get("physical_input_state")
        if isinstance(state, Mapping):
            raw_keys = state.get("keys", ()) or ()
            raw_buttons = state.get("buttons", state.get("mouse_buttons", ())) or ()
            current_keys = {str(value) for value in raw_keys}
            current_buttons = {_button_name(value) for value in raw_buttons}
            event_name = str(row.get("event") or "").casefold()
            if event_name == "keyup" and row.get("key"):
                current_keys.discard(str(row["key"]))
            elif event_name == "keydown" and row.get("key"):
                current_keys.add(str(row["key"]))
            elif event_name == "mouseup":
                current_buttons.discard(_button_name(row.get("button")))
            elif event_name == "mousedown":
                current_buttons.add(_button_name(row.get("button")))
            point, coordinate_space = _coordinate_details(row)
            current_position = point
            current_wheel = int(state.get("wheel", 0) or 0)
            snapshots.append((row, {"keys": sorted(current_keys),
                "mouse_buttons": sorted(current_buttons), "mouse_position": current_position,
                "mouse_coordinate_space": coordinate_space, "wheel": current_wheel}))
            continue
        name = str(row.get("event") or "").casefold()
        key, button = row.get("key"), _button_name(row.get("button"))
        if name == "keydown" and key:
            current_keys.add(str(key))
        elif name == "keyup" and key:
            current_keys.discard(str(key))
        elif name == "mousedown":
            current_buttons.add(button)
        elif name == "mouseup":
            current_buttons.discard(button)
        point, coordinate_space = _coordinate_details(row)
        current_position = point
        if name == "wheel":
            current_wheel = -int(row.get("delta_y", row.get("deltaY", 0)) or 0)
        snapshots.append((row, {"keys": sorted(current_keys),
            "mouse_buttons": sorted(current_buttons), "mouse_position": current_position,
            "mouse_coordinate_space": coordinate_space, "wheel": current_wheel}))
    return snapshots


def _event_time_ms(row: Mapping[str, Any], frame_duration_ms: float,
                   domain: str) -> float | None:
    if domain == "monotonic":
        timestamp = row.get("input_dispatch_monotonic_s")
        return float(timestamp) * 1000.0 if isinstance(timestamp, (int, float)) else None
    if domain == "frame":
        frame = _frame(row, ("input_dispatch_frame", "frame"))
        return frame * frame_duration_ms if frame is not None else None
    game_time = row.get("input_dispatch_game_time_s")
    if isinstance(game_time, (int, float)):
        return float(game_time) * 1000.0
    return None


def _native_terminal_time_ms(rows: Sequence[Mapping[str, Any]],
                             frame_duration_ms: float) -> float | None:
    terminal = next((row for row in reversed(rows)
        if str(row.get("state") or "").casefold() in {
            "completed", "failed", "error", "interrupted", "cancelled"}), None)
    if terminal is None:
        return None
    if terminal.get("termination_timing_source") == "action_start_plus_scheduled_duration":
        return None
    end_time = terminal.get("terminated_at_monotonic_s")
    if isinstance(end_time, (int, float)):
        return float(end_time) * 1000.0
    game_time = terminal.get("terminated_game_time_s")
    if isinstance(game_time, (int, float)):
        return float(game_time) * 1000.0
    end_frame = _frame(terminal, ("terminated_frame", "completed_frame", "end_frame"))
    return end_frame * float(terminal.get("frame_duration_ms") or frame_duration_ms) \
        if end_frame is not None else None


def _feedback_time_ms(row: Mapping[str, Any], frame_duration_ms: float,
                      domain: str) -> float | None:
    if domain == "frame":
        frame = _frame(row, ("observed_frame", "frame"))
        return frame * frame_duration_ms if frame is not None else None
    if domain == "monotonic":
        value = row.get("observed_at_monotonic_s")
        return float(value) * 1000.0 if isinstance(value, (int, float)) else None
    if domain == "game":
        value = row.get("observed_game_time_s")
        return float(value) * 1000.0 if isinstance(value, (int, float)) else None
    return None


def _input_hold_evidence(native_id: str, requested: Mapping[str, Any],
                         dispatches: Sequence[Mapping[str, Any]],
                         completions: Sequence[Mapping[str, Any]],
                         requested_duration_ms: float,
                         frame_duration_ms: float) -> tuple[bool, bool, float]:
    """Return (verified, matched, held_ms) for one native execution chunk."""
    rows = [row for row in completions if str(row.get("execution_id") or "") == native_id]
    terminal = next((row for row in reversed(rows)
        if str(row.get("state") or "").casefold() == "completed"), None)
    if terminal is None:
        return False, False, 0.0
    requested_keys = {str(value) for value in requested.get("keys", ())}
    requested_buttons = {_button_name(value) for value in requested.get("mouse_buttons", ())}
    if not requested_keys and not requested_buttons:
        return True, True, 0.0
    relevant = [row for row in dispatches
        if str(row.get("execution_id") or "") == native_id]
    snapshots = _matched_snapshots(relevant, (native_id,))
    # Some runtimes report actual_input=True with an empty held-state snapshot
    # on the same frame as a physical press dispatch. At that boundary the
    # dispatch edge is more precise evidence; treating the polling snapshot as
    # an intervening release collapses a frame-quantized click to zero hold.
    physical_press_frames = {
        frame for row in relevant
        if str(row.get("event") or "").casefold() in {"keydown", "mousedown"}
        if (frame := _frame(row, ("input_dispatch_frame", "frame"))) is not None
    }
    feedback_rows = [row for row in rows
        if str(row.get("state") or "").casefold() not in {
            "completed", "failed", "error", "interrupted", "cancelled"} and
        (("held_keys" in row and "held_buttons" in row) or
         isinstance(row.get("physical_input_state"), Mapping) and
         "keys" in row["physical_input_state"] and
         ("buttons" in row["physical_input_state"] or
          "mouse_buttons" in row["physical_input_state"])) and
        any(isinstance(row.get(name), (int, float)) for name in (
            "observed_frame", "frame", "observed_at_monotonic_s",
            "observed_game_time_s"))]
    feedback_rows = [row for row in feedback_rows if not (
        row.get("actual_input") is True and
        not (row.get("held_keys") or row.get("held_buttons") or
             (row.get("physical_input_state") or {}).get("keys") or
             (row.get("physical_input_state") or {}).get("buttons") or
             (row.get("physical_input_state") or {}).get("mouse_buttons")) and
        _frame(row, ("observed_frame", "frame")) in physical_press_frames)]
    terminal_has_keys = "held_keys" in terminal or isinstance(
        terminal.get("physical_input_state"), Mapping)
    terminal_has_buttons = "held_buttons" in terminal or isinstance(
        terminal.get("physical_input_state"), Mapping)
    # Use one complete clock domain for the input interval. Converting a
    # frame value and a wall-clock timestamp into milliseconds does not make
    # them comparable.
    timed_rows = [row for row, _ in snapshots]
    if (terminal.get("termination_timing_source") != "action_start_plus_scheduled_duration" and
            isinstance(terminal.get("terminated_at_monotonic_s"), (int, float)) and
            all(isinstance(row.get("input_dispatch_monotonic_s"), (int, float))
                for row in timed_rows) and
            all(isinstance(row.get("observed_at_monotonic_s"), (int, float))
                for row in feedback_rows)):
        clock_domain = "monotonic"
    elif (isinstance(terminal.get("terminated_game_time_s"), (int, float)) and
            all(isinstance(row.get("input_dispatch_game_time_s"), (int, float))
                for row in timed_rows) and
            all(isinstance(row.get("observed_game_time_s"), (int, float))
                for row in feedback_rows)):
        clock_domain = "game"
    elif (terminal.get("termination_timing_source") != "action_start_plus_scheduled_duration" and
            _frame(terminal, ("terminated_frame", "completed_frame", "end_frame")) is not None and
            all(_frame(row, ("input_dispatch_frame", "frame")) is not None
                for row in timed_rows) and
            all(_frame(row, ("observed_frame", "frame")) is not None
                for row in feedback_rows)):
        clock_domain = "frame"
    elif all(_frame(row, ("input_dispatch_frame", "frame")) is not None
             for row in timed_rows) and any(str(row.get("event") or "").casefold() in {
                 "keyup", "mouseup"} for row in relevant):
        # Physical release edges close a confirmed hold interval even when the
        # runtime omits a duplicate native termination timestamp.
        clock_domain = "frame"
    else:
        return False, False, 0.0
    if clock_domain == "monotonic":
        terminal_time = float(terminal["terminated_at_monotonic_s"]) * 1000.0
    elif clock_domain == "game":
        terminal_time = float(terminal["terminated_game_time_s"]) * 1000.0
    elif clock_domain == "frame":
        release_frames = [_frame(row, ("input_dispatch_frame", "frame")) for row in relevant
            if str(row.get("event") or "").casefold() in {"keyup", "mouseup"}]
        terminal_frame = _frame(terminal, ("terminated_frame", "completed_frame", "end_frame"))
        if terminal_frame is None and release_frames:
            terminal_frame = max(float(value) for value in release_frames if value is not None)
        if terminal_frame is None:
            return False, False, 0.0
        terminal_time = terminal_frame * float(terminal.get("frame_duration_ms") or frame_duration_ms)
    input_verified = True
    timed_snapshots = []
    for event, snapshot in snapshots:
        at_ms = _event_time_ms(event, frame_duration_ms, clock_domain)
        if at_ms is None:
            return False, False, 0.0
        timed_snapshots.append((at_ms, event, snapshot))
    for event in feedback_rows:
        at_ms = _feedback_time_ms(event, frame_duration_ms, clock_domain)
        if at_ms is None:
            return False, False, 0.0
        state = event.get("physical_input_state")
        if isinstance(state, Mapping):
            keys = state.get("keys", ()) or ()
            buttons = state.get("buttons", state.get("mouse_buttons", ())) or ()
        else:
            keys = event.get("held_keys", ()) or ()
            buttons = event.get("held_buttons", ()) or ()
        timed_snapshots.append((at_ms, {"event": "runtime_held_state"}, {
            "keys": sorted(str(value) for value in keys),
            "mouse_buttons": sorted(_button_name(value) for value in buttons),
            "mouse_position": None, "mouse_coordinate_space": "pixels",
            "wheel": 0}))
    timed_snapshots.sort(key=lambda item: item[0])
    seen: set[str] = set()
    held_ms = 0.0
    hold_start_ms = None
    all_match = True
    for index, (at_ms, event, snapshot) in enumerate(timed_snapshots):
        next_ms = timed_snapshots[index + 1][0] if index + 1 < len(timed_snapshots) else terminal_time
        held_keys = set(snapshot.get("keys", ()))
        held_buttons = set(snapshot.get("mouse_buttons", ()))
        seen.update(f"keys:{value}" for value in requested_keys & held_keys)
        seen.update(f"mouse_buttons:{value}" for value in requested_buttons & held_buttons)
        concurrent = requested_keys.issubset(held_keys) and requested_buttons.issubset(held_buttons)
        if concurrent:
            if hold_start_ms is None:
                hold_start_ms = at_ms
            held_ms += max(0.0, min(next_ms, terminal_time) - at_ms)
        if hold_start_ms is not None:
            quantized_hold_ms = _quantized_duration_ms(requested_duration_ms,
                frame_duration_ms)
            hold_end_ms = hold_start_ms + quantized_hold_ms
            segment_end = min(next_ms, hold_end_ms)
            event_name = str(event.get("event") or "").casefold()
            explicit_release = event_name in {"keyup", "mouseup"}
            unexpected = (not held_keys.issubset(requested_keys) or
                not held_buttons.issubset(requested_buttons))
            missing_without_release = (not concurrent and not explicit_release)
            if at_ms < hold_end_ms and segment_end > at_ms and (
                    unexpected or missing_without_release):
                all_match = False
    if hold_start_ms is None:
        all_match = False
    expected = {f"keys:{value}" for value in requested_keys} | {
        f"mouse_buttons:{value}" for value in requested_buttons}
    if not expected.issubset(seen):
        input_verified = False
    has_release = any(str(row.get("event") or "").casefold() in {"keyup", "mouseup"}
        for row in relevant)
    if not has_release and not (terminal_has_keys and terminal_has_buttons):
        input_verified = False
    return input_verified, all_match, held_ms


def verify_script_step(*, script_id: str | None, script_execution_id: str | None,
        step_index: int, requested_inputs: Mapping[str, Any] | None, requested_duration_ms: float,
        dispatch_events: Sequence[Mapping[str, Any]],
        completion_events: Sequence[Mapping[str, Any]], frame_duration_ms: float | None = None,
        viewport: tuple[float, float] | None = None,
        final_chunk: bool | None = None) -> ScriptExecutionRecord:
    """Verify a canonical script step using all correlated dispatch and native evidence."""
    invocation = str(script_execution_id or "")
    if not isinstance(requested_inputs, Mapping):
        return ScriptExecutionRecord(script_id=script_id,
            script_execution_id=invocation or None, step_index=int(step_index),
            native_execution_ids=tuple(dict.fromkeys(str(row.get("execution_id"))
                for row in (*dispatch_events, *completion_events)
                if row.get("execution_id") is not None)), requested_inputs={},
            confirmed_physical_inputs=None, requested_duration_ms=float(requested_duration_ms),
            actual_duration_ms=None, actual_hold_duration_ms=None,
            requested_duration_frames=None, actual_duration_frames=None,
            actual_hold_duration_frames=None, status="unverified",
            native_execution_pending=False)
    if frame_duration_ms is None:
        frame_values = {float(row["frame_duration_ms"]) for row in completion_events
            if isinstance(row.get("frame_duration_ms"), (int, float)) and
            not isinstance(row.get("frame_duration_ms"), bool) and
            math.isfinite(float(row["frame_duration_ms"])) and
            float(row["frame_duration_ms"]) > 0}
        if len(frame_values) == 1:
            frame_duration_ms = next(iter(frame_values))
    frame_parameters_valid = (isinstance(frame_duration_ms, (int, float)) and
        not isinstance(frame_duration_ms, bool) and math.isfinite(float(frame_duration_ms)) and
        float(frame_duration_ms) > 0)
    normalized_position = requested_inputs.get("mouse_position")
    viewport_valid = (isinstance(viewport, (tuple, list)) and len(viewport) == 2 and
        all(isinstance(value, (int, float)) and not isinstance(value, bool) and
            math.isfinite(float(value)) and float(value) > 0 for value in viewport))
    if (not frame_parameters_valid or normalized_position is not None and not viewport_valid):
        return ScriptExecutionRecord(script_id=script_id,
            script_execution_id=invocation or None, step_index=int(step_index),
            native_execution_ids=tuple(dict.fromkeys(str(row.get("execution_id"))
                for row in (*dispatch_events, *completion_events)
                if row.get("execution_id") is not None)), requested_inputs=dict(requested_inputs),
            confirmed_physical_inputs=None, requested_duration_ms=float(requested_duration_ms),
            actual_duration_ms=None, actual_hold_duration_ms=None,
            requested_duration_frames=None, actual_duration_frames=None,
            actual_hold_duration_frames=None, status="unverified",
            native_execution_pending=False)
    frame_duration_ms = float(frame_duration_ms)
    viewport = (float(viewport[0]), float(viewport[1])) if viewport_valid else (1.0, 1.0)
    dispatches = [row for row in dispatch_events
        if str(row.get("script_execution_id") or "") == invocation and
        isinstance(row.get("script_step_index"), int) and
        not isinstance(row.get("script_step_index"), bool) and
        row.get("script_step_index") == step_index]
    completions = [row for row in completion_events
        if str(row.get("script_execution_id") or "") == invocation and
        isinstance(row.get("script_step_index"), int) and
        not isinstance(row.get("script_step_index"), bool) and
        row.get("script_step_index") == step_index]
    unique_dispatches = list({_event_key(row, dispatch=True): row for row in dispatches}.values())
    unique_completions = list({_event_key(row, dispatch=False): row for row in completions}.values())
    if unique_dispatches:
        for timestamp_key in ("input_dispatch_game_time_s", "input_dispatch_frame",
                              "input_dispatch_monotonic_s"):
            if all(isinstance(row.get(timestamp_key), (int, float)) for row in unique_dispatches):
                unique_dispatches.sort(key=lambda row: float(row[timestamp_key]))
                break
    completion_native_ids = tuple(dict.fromkeys(str(row.get("execution_id"))
        for row in unique_completions if row.get("execution_id") is not None))
    dispatch_native_ids = tuple(dict.fromkeys(str(row.get("execution_id"))
        for row in unique_dispatches if row.get("execution_id") is not None))
    native_ids = tuple(dict.fromkeys((*completion_native_ids, *dispatch_native_ids)))
    durations, native_states = _native_durations(unique_completions, frame_duration_ms,
        unique_dispatches)
    actual_ms = sum(durations.values()) if durations else None
    fps = 1000.0 / max(float(frame_duration_ms), 1e-6)
    requested_frames = quantize_duration_frames(requested_duration_ms, fps)
    actual_frames = (int(round(actual_ms / frame_duration_ms))
        if actual_ms is not None else None)
    completed_native_ids = [native_id for native_id, state in native_states.items()
        if state == "completed"]
    all_completed_chunks_timed = bool(completed_native_ids) and all(
        native_id in durations for native_id in completed_native_ids)
    requested_position = requested_inputs.get("mouse_position")
    requested_coordinate_space = str(requested_inputs.get("mouse_coordinate_space",
        requested_inputs.get("coordinate_space", "normalized"))).casefold()
    requested = {"keys": sorted(str(value) for value in requested_inputs.get("keys", ())),
        "mouse_buttons": sorted(_button_name(value) for value in requested_inputs.get("mouse_buttons", ())),
        "mouse_position": requested_position,
        "mouse_coordinate_space": requested_coordinate_space,
        "wheel": int(requested_inputs.get("wheel", 0) or 0)}
    # Inputs from an execution that has no completion record are not confirmation
    # evidence. They still matter when they match the requested input, below, so
    # that a missing completion cannot be hidden by another completed chunk.
    snapshot_pairs = _matched_snapshots(unique_dispatches, completion_native_ids)
    snapshots = [snapshot for _, snapshot in snapshot_pairs]
    width, height = viewport
    expected_position = ([float(requested_position[0]) * width,
        float(requested_position[1]) * height]
        if requested_position is not None and requested_coordinate_space == "normalized"
        else [float(value) for value in requested_position]
        if requested_position is not None else None)
    def matches(snapshot: Mapping[str, Any]) -> bool:
        if (set(snapshot.get("keys", ())) != set(requested["keys"]) or
                set(snapshot.get("mouse_buttons", ())) != set(requested["mouse_buttons"])):
            return False
        if int(snapshot.get("wheel", 0) or 0) != requested["wheel"]:
            return False
        actual_position = snapshot.get("mouse_position")
        if expected_position is None:
            return True
        if actual_position is None:
            return False
        if str(snapshot.get("mouse_coordinate_space", "pixels")).casefold() == "normalized":
            actual_position = [float(actual_position[0]) * width, float(actual_position[1]) * height]
        return all(abs(float(a) - float(b)) <= 2.0 for a, b in zip(actual_position, expected_position))
    idle = not (requested["keys"] or requested["mouse_buttons"] or requested["wheel"] or
        requested_position is not None)
    completion_snapshots = []
    completion_snapshot_pairs = []
    completion_input_evidence = False
    completion_has_held_state = False
    for row in unique_completions:
        state = row.get("physical_input_state")
        has_input_state = (("held_keys" in row and "held_buttons" in row) or
            isinstance(state, Mapping) and "keys" in state and
            ("buttons" in state or "mouse_buttons" in state))
        if not has_input_state:
            continue
        completion_input_evidence = True
        completion_has_held_state = completion_has_held_state or has_input_state
        if isinstance(state, Mapping):
            keys = state.get("keys", ()) or ()
            buttons = state.get("buttons", state.get("mouse_buttons", ())) or ()
            wheel = state.get("wheel", 0)
            point = _coordinate(row)
        else:
            keys = row.get("held_keys", ()) or ()
            buttons = row.get("held_buttons", ()) or ()
            wheel = row.get("wheel", 0)
            point = row.get("pointer")
        if isinstance(point, Mapping):
            point = [point.get("x"), point.get("y")]
        snapshot = {"keys": sorted(str(value) for value in keys),
            "mouse_buttons": sorted(_button_name(value) for value in buttons),
            "mouse_position": point, "mouse_coordinate_space": str(
                (state.get("coordinate_space") if isinstance(state, Mapping) else
                 row.get("coordinate_space", "pixels")) or "pixels").casefold(),
            "wheel": int(wheel or 0)}
        completion_snapshots.append(snapshot)
        completion_snapshot_pairs.append((row, snapshot))
    matching = next((row for row in snapshots if matches(row)), None)
    unexpected_input = any(
        not set(snapshot.get("keys", ())).issubset(set(requested["keys"])) or
        not set(snapshot.get("mouse_buttons", ())).issubset(set(requested["mouse_buttons"])) or
        (int(snapshot.get("wheel", 0) or 0) != requested["wheel"] and
         int(snapshot.get("wheel", 0) or 0) != 0)
        for snapshot in snapshots)
    # A no-input step is an explicit terminal release target. Runtime feedback
    # during an intermediate running chunk may still report the inputs held by
    # the preceding chunk; only terminal completion feedback may contradict the
    # requested release. For held steps, every terminal snapshot still matters.
    release_requested = not requested["keys"] and not requested["mouse_buttons"]
    final_native_id = completed_native_ids[-1] if completed_native_ids else None
    terminal_completion_snapshots = [snapshot for row, snapshot in completion_snapshot_pairs
        if (final_chunk is not False and
            (not release_requested or str(row.get("execution_id") or "") ==
             str(final_native_id or "")) and
            str(row.get("state") or "").casefold() in {
                "completed", "failed", "error", "interrupted", "cancelled"})]
    states_to_check = terminal_completion_snapshots if release_requested else completion_snapshots
    runtime_held_mismatch = any(
        not set(snapshot.get("keys", ())).issubset(set(requested["keys"])) or
        not set(snapshot.get("mouse_buttons", ())).issubset(set(requested["mouse_buttons"]))
        for snapshot in states_to_check)
    # A requested action must be evidenced within each native chunk that contributes
    # physical duration; a matching key and button from separate snapshots is not enough.
    idle_unexpected_event = any(str(row.get("event") or "").casefold() in {
        "keydown", "mousedown", "mousemove", "wheel"} for row in unique_dispatches)
    if idle:
        input_ok = (completion_input_evidence and not idle_unexpected_event and
            (final_chunk is False or bool(terminal_completion_snapshots) and
             all(matches(snapshot) for snapshot in terminal_completion_snapshots)))
    else:
        input_ok = matching is not None and all(
            any(str(row.get("execution_id") or "") == native_id and matches(snapshot)
                for row, snapshot in snapshot_pairs)
            for native_id in durations)
    hold_evidence = [
        _input_hold_evidence(native_id, requested, unique_dispatches,
            unique_completions, requested_duration_ms, frame_duration_ms)
        for native_id in completed_native_ids]
    hold_verified = all(row[0] for row in hold_evidence) if requested["keys"] or requested["mouse_buttons"] else True
    hold_matched = all(row[1] for row in hold_evidence) if requested["keys"] or requested["mouse_buttons"] else True
    held_ms = sum(row[2] for row in hold_evidence) if hold_evidence else (actual_ms or 0.0)
    has_requested_holds = bool(requested["keys"] or requested["mouse_buttons"])
    held_frames = (int(round(held_ms / frame_duration_ms)) if has_requested_holds else actual_frames)
    states = list(native_states.values())
    failure = any(state in {"failed", "error"} for state in states)
    interrupted = any(state in {"interrupted", "cancelled"} for state in states)
    active = any(state not in {"completed", "failed", "error", "interrupted", "cancelled"}
        for state in states)
    requested_native_without_completion = bool(
        set(dispatch_native_ids) - set(completion_native_ids))
    # Wheel movement is an impulse even when the same native action positions
    # the pointer. Pointer coordinates are independently checked by matches().
    wheel_impulse_only = bool(requested["wheel"] and not requested["keys"] and
        not requested["mouse_buttons"])
    duration_applicable = requested_duration_ms > 0 and not wheel_impulse_only
    hold_duration_satisfied = (not has_requested_holds or held_frames is not None and
        held_frames > 0 and held_frames >= requested_frames)
    duration_ok = (all_completed_chunks_timed and
        (not duration_applicable or actual_frames is not None and
         actual_frames == requested_frames) and
        hold_duration_satisfied)
    if failure:
        status = "failed"
    elif interrupted:
        status = "interrupted"
    elif active:
        status = "pending"
    elif requested_native_without_completion:
        status = "unverified"
    elif not unique_completions:
        status = "partial" if unique_dispatches else "unverified"
    elif not durations or not all_completed_chunks_timed:
        status = "unverified"
    elif idle and (not completion_input_evidence or not completion_has_held_state):
        status = "unverified"
    elif not idle and not unique_dispatches:
        status = "unverified"
    elif unexpected_input or runtime_held_mismatch:
        status = "mismatch"
    elif (not input_ok or (hold_verified and not hold_matched)) and (
            snapshots or completion_snapshots or idle_unexpected_event):
        status = "mismatch"
    elif final_chunk is False:
        # A non-final native chunk must never consume frame-rounding tolerance
        # to claim that canonical script time has elapsed. Adapter timing is
        # frame-quantized already (e.g. 198 ms at 20 FPS is measured as 200 ms).
        # Continue until measured frames cover the full requested step.
        quantized_duration_reached = (actual_frames is not None and
            actual_frames >= requested_frames)
        status = ("completed" if input_ok and duration_ok and quantized_duration_reached and
            (not has_requested_holds or hold_verified and hold_matched)
            else "pending")
    elif (not wheel_impulse_only and actual_frames is not None and requested_frames > 0 and
          actual_frames < requested_frames) or (
          hold_verified and has_requested_holds and
          not hold_duration_satisfied):
        status = "partial"
    elif not hold_verified:
        status = "unverified"
    elif not input_ok:
        status = "partial"
    elif not duration_ok:
        status = "unverified"
    else:
        status = "completed"
    confirmed = matching if matching is not None else (snapshots[-1] if snapshots else None)
    return ScriptExecutionRecord(script_id=str(script_id) if script_id else None,
        script_execution_id=invocation or None, step_index=int(step_index),
        native_execution_ids=native_ids, requested_inputs=requested,
        confirmed_physical_inputs=confirmed if unique_dispatches else None,
        requested_duration_ms=float(requested_duration_ms), actual_duration_ms=actual_ms,
        actual_hold_duration_ms=(held_ms if has_requested_holds else actual_ms),
        requested_duration_frames=requested_frames,
        actual_duration_frames=actual_frames,
        actual_hold_duration_frames=held_frames,
        status=status, native_execution_pending=active)


class ScriptStepEvidenceAccumulator:
    """Deduplicate and retain native evidence across observations for one script step."""
    def __init__(self, *, script_id: str | None, script_execution_id: str,
                 step_index: int, requested_inputs: Mapping[str, Any],
                 requested_duration_ms: float, frame_duration_ms: float = 50.0,
                 viewport: tuple[float, float] = (1280.0, 720.0)):
        self.script_id = script_id
        self.script_execution_id = str(script_execution_id)
        self.step_index = int(step_index)
        self.requested_inputs = dict(requested_inputs)
        self.requested_duration_ms = float(requested_duration_ms)
        self.frame_duration_ms = float(frame_duration_ms)
        self.viewport = viewport
        self.dispatch_events: dict[tuple[Any, ...], Mapping[str, Any]] = {}
        self.completion_events: dict[tuple[Any, ...], Mapping[str, Any]] = {}
        self.final_chunk: bool | None = None

    def add(self, *, dispatch_events: Sequence[Mapping[str, Any]] = (),
            completion_events: Sequence[Mapping[str, Any]] = (),
            final_chunk: bool | None = None) -> ScriptExecutionRecord:
        for row in dispatch_events:
            if (str(row.get("script_execution_id") or "") != self.script_execution_id or
                    not isinstance(row.get("script_step_index"), int) or
                    isinstance(row.get("script_step_index"), bool) or
                    row.get("script_step_index") != self.step_index):
                continue
            self.dispatch_events[_event_key(row, dispatch=True)] = dict(row)
        for row in completion_events:
            if (str(row.get("script_execution_id") or "") != self.script_execution_id or
                    not isinstance(row.get("script_step_index"), int) or
                    isinstance(row.get("script_step_index"), bool) or
                    row.get("script_step_index") != self.step_index):
                continue
            self.completion_events[_event_key(row, dispatch=False)] = dict(row)
        if final_chunk is not None:
            self.final_chunk = bool(final_chunk)
        return self.record()

    def record(self) -> ScriptExecutionRecord:
        return verify_script_step(script_id=self.script_id,
            script_execution_id=self.script_execution_id, step_index=self.step_index,
            requested_inputs=self.requested_inputs,
            requested_duration_ms=self.requested_duration_ms,
            dispatch_events=list(self.dispatch_events.values()),
            completion_events=list(self.completion_events.values()),
            frame_duration_ms=self.frame_duration_ms, viewport=self.viewport,
            final_chunk=self.final_chunk)


def verify_trace_script_steps(events: Sequence[Mapping[str, Any]]) -> list[ScriptExecutionRecord]:
    """Assemble arbitration, dispatch and native events into shared step records."""
    selections: dict[tuple[str, int], list[Mapping[str, Any]]] = {}
    dispatches: dict[tuple[str, int], list[Mapping[str, Any]]] = {}
    completions: dict[tuple[str, int], list[Mapping[str, Any]]] = {}
    for event in events:
        payload = event.get("payload") if isinstance(event.get("payload"), Mapping) else {}
        correlations = event.get("correlations") if isinstance(event.get("correlations"), Mapping) else {}
        value = {**correlations, **payload}
        invocation = str(value.get("script_execution_id") or "")
        step = value.get("script_step_index", value.get("step_index"))
        if not invocation or not isinstance(step, int) or isinstance(step, bool):
            continue
        key = (invocation, step)
        kind = str(event.get("event_type") or "")
        if kind == "gcastarter.script_arbitration" and value.get("script_id"):
            selections.setdefault(key, []).append(value)
        elif kind == "input.dispatched":
            dispatches.setdefault(key, []).append(value)
        elif kind in {"action.execution", "action.execution_feedback"}:
            completions.setdefault(key, []).append(value)
    records = []
    for key in sorted(set(selections) | set(dispatches) | set(completions)):
        invocation, step_index = key
        selected = selections.get(key, [])
        native = completions.get(key, [])
        physical = dispatches.get(key, [])
        exemplar = selected[0] if selected else native[0] if native else physical[0]
        canonical_inputs = next((row.get("requested_inputs") for row in selected
            if isinstance(row.get("requested_inputs"), Mapping)), None)
        canonical_ms = next((float(row["step_duration_ms"]) for row in selected
            if isinstance(row.get("step_duration_ms"), (int, float))), None)
        duration_ms = canonical_ms if canonical_ms is not None else sum(
            float(row.get("dispatched_ms") or 0) for row in selected)
        width = next((float(row["viewport_width"]) for row in selected
                      if isinstance(row.get("viewport_width"), (int, float))), None)
        height = next((float(row["viewport_height"]) for row in selected
                       if isinstance(row.get("viewport_height"), (int, float))), None)
        frame_candidates = [float(row["frame_duration_ms"]) for row in
            [*selected, *native] if isinstance(row.get("frame_duration_ms"), (int, float)) and
            not isinstance(row.get("frame_duration_ms"), bool) and
            math.isfinite(float(row["frame_duration_ms"])) and
            float(row["frame_duration_ms"]) > 0]
        frame_ms = frame_candidates[0] if frame_candidates and all(
            abs(value - frame_candidates[0]) < 1e-6 for value in frame_candidates) else None
        chunk_flags = [row.get("script_step_final_chunk") for row in selected
            if isinstance(row.get("script_step_final_chunk"), bool)]
        final_chunk = any(chunk_flags) if chunk_flags else None
        records.append(verify_script_step(script_id=exemplar.get("script_id"),
            script_execution_id=invocation, step_index=step_index,
            requested_inputs=canonical_inputs, requested_duration_ms=duration_ms,
            dispatch_events=physical, completion_events=native,
            frame_duration_ms=frame_ms,
            viewport=(width, height) if width is not None and height is not None else None,
            final_chunk=final_chunk))
    return records
