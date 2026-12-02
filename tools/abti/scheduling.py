"""Attribute skipped ticks to measured work that overlaps their boundaries."""
from collections import defaultdict
from statistics import median

from .priority_checks import _number


def scheduling_attribution(events, gaps, interval_s=0.2):
    spans = defaultdict(list)
    offsets = defaultdict(list)
    decision_spans = defaultdict(list)

    def add(event, name, start, end):
        if _number(start) and _number(end) and start <= end:
            spans[event.get("episode_id")].append((start, end, name))

    for event in events:
        row = event.get("payload") or {}
        kind = event.get("event_type")
        if kind in {"observation.available", "runtime.observation_timing"}:
            start, end = row.get("capture_started_monotonic_s"), row.get("capture_completed_monotonic_s")
            step = row.get("step")
            startup = (row.get("capture_phase") == "startup" or step == 0 or
                       str(row.get("observation_id", "")).endswith(":0"))
            add(event, "startup_capture" if startup else "steady_capture", start, end)
            add(event, "screenshot_persistence", end, row.get("persistence_completed_monotonic_s"))
        elif kind == "input.dispatched":
            relative, absolute = row.get("t"), row.get("input_dispatch_monotonic_s")
            if _number(relative) and _number(absolute):
                offsets[event.get("episode_id")].append(absolute - relative)
        elif kind == "runtime.decision_timing":
            # This event is emitted independently of the agent.decision event;
            # it is the authoritative enclosing span when phase instrumentation
            # is absent or leaves a gap.
            start = row.get("decision_started_monotonic_s")
            end = row.get("decision_completed_monotonic_s")
            if _number(start) and _number(end) and start <= end:
                decision_spans[event.get("episode_id")].append((start, end, "decision",
                    row.get("observation_id") or (event.get("correlations") or {}).get("observation_id")))
        elif kind == "agent.decision":
            phases = (row.get("hybrid") or {}).get("decision_phase_monotonic_s") or {}
            start = row.get("decision_started_monotonic_s")
            end = row.get("decision_completed_monotonic_s")
            if _number(start) and _number(end) and start <= end:
                decision_spans[event.get("episode_id")].append((start, end, "decision",
                    row.get("observation_id") or (event.get("correlations") or {}).get("observation_id")))
            for name, timestamps in phases.items():
                if isinstance(timestamps, list) and len(timestamps) == 2:
                    add(event, name, *timestamps)
            if not phases:
                add(event, "decision", row.get("decision_started_monotonic_s"),
                    row.get("decision_completed_monotonic_s"))

    # Older traces omit the absolute grid deadline. Physical dispatch records
    # carry both clocks and can independently establish an episode origin.
    origins = {episode: median(values) for episode, values in offsets.items()
               if len(values) >= 2 and max(values) - min(values) < 0.002}
    findings = []
    for event in gaps:
        row = event["payload"]
        end = row.get("scheduled_boundary_monotonic_s")
        if not _number(end) and _number(row.get("capture_started_monotonic_s")) and _number(row.get("boundary_lateness_s")):
            end = row["capture_started_monotonic_s"] - row["boundary_lateness_s"]
        counts = defaultdict(int)
        clock = "recorded"
        episode = event.get("episode_id")
        if not _number(end) and episode in origins and _number(row.get("current_tick")):
            end = origins[episode] + row["current_tick"] * interval_s
            clock = "reconstructed_from_dispatch"
        first = row.get("first_skipped_deadline_monotonic_s")
        if not _number(first) and _number(end):
            first = end - int(row["missed"]) * interval_s
        for offset in range(int(row["missed"])):
            tick = first + offset * interval_s if _number(first) else None
            phases = sorted({name for start, stop, name in spans[event.get("episode_id")]
                             if tick is not None and start <= tick < stop})
            # Prefer specific phases. If their instrumentation leaves a gap,
            # use the measured enclosing decision interval before declaring it
            # unresolved. Startup/steady capture spans remain specific phases.
            if tick is not None and not phases:
                target_ids = {row.get('observation_id'), row.get('previous_observation_id')} - {None}
                candidates = decision_spans[event.get("episode_id")]
                correlated = [item for item in candidates if item[3] in target_ids] if target_ids else []
                if correlated:
                    candidates = correlated
                phases = sorted({name for start, stop, name, _ in candidates
                                 if start <= tick < stop})
            counts[" + ".join(phases) if phases else "unresolved"] += 1
        findings.append({"game": event.get("game_id"), "event_id": event.get("event_id"),
                         "observation_id": row.get("observation_id"),
                         "previous_observation_id": row.get("previous_observation_id"),
                         "missed": row["missed"], "clock": clock if _number(first) else "unavailable",
                         "phase_overlap": dict(counts)})
    return findings
