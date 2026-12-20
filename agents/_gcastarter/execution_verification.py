"""Authoritative verification of GCA Starter script-step execution evidence."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Mapping, Sequence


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
    status: str

    @property
    def confirmed(self) -> bool:
        return self.status == "completed"

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["native_execution_ids"] = list(self.native_execution_ids)
        value["confirmed"] = self.confirmed
        return value


def _inputs(event: Mapping[str, Any]) -> dict[str, Any]:
    state = event.get("physical_input_state")
    if isinstance(state, Mapping):
        return {"keys": sorted(str(v) for v in state.get("keys", ())),
            "mouse_buttons": sorted(str(v) for v in state.get("buttons", ())),
            "mouse_position": ([state.get("x"), state.get("y")]
                if isinstance(state.get("x"), (int, float)) and
                   isinstance(state.get("y"), (int, float)) else None),
            "wheel": int(state.get("wheel", 0) or 0)}
    event_name = str(event.get("event") or "")
    return {"keys": ([str(event["key"])] if event_name == "keydown" and event.get("key") else []),
        "mouse_buttons": ([str(event.get("button") or "left")]
            if event_name == "mousedown" else []),
        "mouse_position": ([event["x"], event["y"]]
            if isinstance(event.get("x"), (int, float)) and
               isinstance(event.get("y"), (int, float)) else None),
        "wheel": int(event.get("wheel", 0) or 0)}


def verify_script_step(*, script_id: str | None, script_execution_id: str | None,
        step_index: int, requested_inputs: Mapping[str, Any], requested_duration_ms: float,
        dispatch_events: Sequence[Mapping[str, Any]],
        completion_events: Sequence[Mapping[str, Any]], frame_duration_ms: float = 50.0,
        viewport: tuple[float, float] = (1280.0, 720.0)) -> ScriptExecutionRecord:
    """Return one canonical execution record from dispatch and native completion evidence."""
    invocation = str(script_execution_id or "")
    dispatches = [row for row in dispatch_events
        if (not row.get("script_execution_id") or str(row.get("script_execution_id")) == invocation)
        and (row.get("script_step_index") is None or row.get("script_step_index") == step_index)]
    completions = [row for row in completion_events
        if (not row.get("script_execution_id") or str(row.get("script_execution_id")) == invocation)
        and (row.get("script_step_index") is None or row.get("script_step_index") == step_index)]
    native_ids = tuple(dict.fromkeys(str(row.get("execution_id")) for row in completions
        if row.get("execution_id") is not None))
    states = [str(row.get("state") or "").casefold() for row in completions]
    requested = {"keys": sorted(str(v) for v in requested_inputs.get("keys", ())),
        "mouse_buttons": sorted(str(v) for v in requested_inputs.get("mouse_buttons", ())),
        "mouse_position": requested_inputs.get("mouse_position"),
        "wheel": int(requested_inputs.get("wheel", 0) or 0)}
    terminal = next((row for row in reversed(completions) if str(row.get("state") or "").casefold()
        in {"completed", "failed", "error", "interrupted", "cancelled"}), None)
    actual_ms = None
    if terminal is not None:
        start = terminal.get("started_at_monotonic_s")
        end = terminal.get("terminated_at_monotonic_s", terminal.get("completed_at_monotonic_s"))
        if isinstance(start, (int, float)) and isinstance(end, (int, float)):
            actual_ms = max(0.0, (float(end) - float(start)) * 1000.0)
    state_rows = [_inputs(row) for row in dispatches if isinstance(row.get("physical_input_state"), Mapping)]
    if state_rows:
        confirmed = state_rows[-1]
    else:
        keys = {str(row.get("key")) for row in dispatches if row.get("event") == "keydown"}
        buttons = {str(row.get("button") or "left") for row in dispatches if row.get("event") == "mousedown"}
        wheel = sum(int(row.get("delta_y", row.get("deltaY", 0)) or 0)
                    for row in dispatches if row.get("event") == "wheel")
        pointer = next((row for row in reversed(dispatches)
                        if isinstance(row.get("x"), (int, float)) and
                           isinstance(row.get("y"), (int, float))), None)
        confirmed = {"keys": sorted(keys), "mouse_buttons": sorted(buttons),
            "mouse_position": ([pointer["x"], pointer["y"]] if pointer else None),
            "wheel": wheel}
    requested_position = requested["mouse_position"]
    if requested_position is not None and confirmed.get("mouse_position") is not None:
        width, height = viewport
        expected_position = [float(requested_position[0]) * width,
                             float(requested_position[1]) * height]
        position_ok = all(abs(float(a) - float(b)) <= 2.0
                          for a, b in zip(confirmed["mouse_position"], expected_position))
    else:
        position_ok = requested_position is None
    idle = not (requested["keys"] or requested["mouse_buttons"] or requested["wheel"] or
                requested_position is not None)
    inputs_ok = (set(requested["keys"]) == set(confirmed["keys"]) and
        set(requested["mouse_buttons"]) == set(confirmed["mouse_buttons"]) and
        int(requested["wheel"]) == int(confirmed["wheel"]) and position_ok)
    tolerance = max(float(frame_duration_ms), float(requested_duration_ms) * 0.1) + 1.0
    duration_ok = (actual_ms is not None and requested_duration_ms >= 0 and
        (requested_duration_ms == 0 or abs(actual_ms - requested_duration_ms) <= tolerance))
    if any(state in {"failed", "error"} for state in states):
        status = "failed"
    elif any(state in {"interrupted", "cancelled"} for state in states):
        status = "interrupted"
    elif terminal is None:
        status = "partial" if dispatches else "unverified"
    elif str(terminal.get("state") or "").casefold() != "completed":
        status = "unverified"
    elif not idle and not dispatches:
        status = "unverified"
    elif ((requested["keys"] and confirmed["keys"] and
            not set(requested["keys"]).intersection(confirmed["keys"])) or
          (requested["mouse_buttons"] and confirmed["mouse_buttons"] and
            not set(requested["mouse_buttons"]).intersection(confirmed["mouse_buttons"]))):
        status = "failed"
    elif not inputs_ok or not duration_ok:
        status = "partial"
    else:
        status = "completed"
    return ScriptExecutionRecord(script_id=str(script_id) if script_id else None,
        script_execution_id=invocation or None, step_index=int(step_index),
        native_execution_ids=native_ids, requested_inputs=requested,
        confirmed_physical_inputs=confirmed if dispatches else None,
        requested_duration_ms=float(requested_duration_ms), actual_duration_ms=actual_ms,
        status=status)


def verify_trace_script_steps(events: Sequence[Mapping[str, Any]]) -> list[ScriptExecutionRecord]:
    """Assemble V2 arbitration, dispatch and native events into shared step records."""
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
        elif kind == "action.execution":
            completions.setdefault(key, []).append(value)
    records = []
    for key in sorted(set(selections) | set(dispatches) | set(completions)):
        invocation, step_index = key
        selected = selections.get(key, [])
        native = completions.get(key, [])
        physical = dispatches.get(key, [])
        exemplar = (selected[0] if selected else native[0] if native else physical[0])
        action_rows = [action for row in native for action in row.get("actions", ())
                       if isinstance(action, Mapping)]
        keys: set[str] = set()
        buttons: set[str] = set()
        wheel = 0
        mouse_position = None
        for action in action_rows:
            keys.update(str(value) for value in action.get("keys", ()) or ())
            buttons.update(str(value) for value in action.get("mouse_buttons", ()) or ())
            buttons.update(str(value) for value in action.get("buttons", ()) or ())
            wheel += int(action.get("wheel", 0) or 0)
            mouse_position = (action.get("mouse_position", action.get("position"))
                if action.get("mouse_position", action.get("position")) is not None
                else mouse_position)
            for step in action.get("steps", ()) or ():
                if isinstance(step, Mapping):
                    keys.update(str(value) for value in step.get("keys", ()) or ())
                    buttons.update(str(value) for value in step.get("mouse_buttons", ()) or ())
                    buttons.update(str(value) for value in step.get("buttons", ()) or ())
                    wheel += int(step.get("wheel", 0) or 0)
                    if step.get("mouse_position", step.get("position")) is not None:
                        mouse_position = step.get("mouse_position", step.get("position"))
        duration_ms = sum(float(row.get("dispatched_ms") or 0) for row in selected)
        if duration_ms <= 0:
            duration_ms = sum(float(row.get("expected_duration_s") or 0) * 1000 for row in native)
        width = next((float(row["viewport_width"]) for row in selected
                      if isinstance(row.get("viewport_width"), (int, float))), 1280.0)
        height = next((float(row["viewport_height"]) for row in selected
                       if isinstance(row.get("viewport_height"), (int, float))), 720.0)
        frame_ms = max([float(row.get("frame_duration_ms", 50.0)) for row in native] or [50.0])
        records.append(verify_script_step(script_id=exemplar.get("script_id"),
            script_execution_id=invocation, step_index=step_index,
            requested_inputs={"keys": sorted(keys), "mouse_buttons": sorted(buttons),
                "mouse_position": mouse_position, "wheel": wheel},
            requested_duration_ms=duration_ms, dispatch_events=physical,
            completion_events=native, frame_duration_ms=frame_ms,
            viewport=(width, height)))
    return records
