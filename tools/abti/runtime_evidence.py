"""Decision and executor evidence shared by ABTI reports and checks."""
from collections import Counter


def episode_runtime(events, *, minimum_gap_s=8.0):
    decisions = []
    inputs = []
    actions = []
    for event in events:
        kind = event.get("event_type")
        payload = event.get("payload") or {}
        elapsed = event.get("elapsed_gameplay_s")
        if kind in {"agent.decision", "legacy.decisions"} and isinstance(elapsed, (int, float)):
            decisions.append((elapsed, payload, event))
        elif kind in {"input.dispatched", "legacy.inputs"}:
            inputs.append((elapsed, payload))
        elif kind in {"action.execution", "legacy.actions"}:
            actions.append(payload)
    decisions.sort(key=lambda row: row[0])
    timed_inputs = sorted((t, i) for i, (t, _) in enumerate(inputs) if isinstance(t, (int, float)))
    state_seconds = Counter()
    transitions = owned = suppressed = opportunities = samples = selected = recognized = 0
    last_state = None
    recovery = None
    rejections = set()
    gaps = []
    start = end = neighbor = None
    longest_owned_gap = owned_gap = 0.0
    cursor = 0

    def finish():
        if start is not None and end[0] - start[0] >= minimum_gap_s:
            first, last = start[2], end[2]
            gaps.append({
                "game_id": first.get("game_id"), "start_s": start[0], "end_s": end[0],
                "duration_s": round(end[0] - start[0], 3),
                "first_observation_id": first["payload"].get("observation_id") or
                    f"{first.get('episode_id')}:{first['payload'].get('step')}",
                "last_observation_id": last["payload"].get("observation_id") or
                    f"{last.get('episode_id')}:{last['payload'].get('step')}",
                "preceding_execution_id": neighbor,
                "event": first, "lifecycle_owned": bool(start[1]["hybrid"].get("execution_lifecycle_owner")),
            })

    previous_input = None
    for index, (t, payload, event) in enumerate(decisions):
        hybrid = payload.get("hybrid") or {}
        lifecycle = hybrid.get("lifecycle") or {}
        state = lifecycle.get("state")
        dt = max(0, decisions[index + 1][0] - t) if index + 1 < len(decisions) else 0
        if state:
            samples += 1
            state_seconds[state] += dt
            transitions += int(bool(lifecycle.get("transition")) or last_state is not None and last_state != state)
            last_state = state
        owner = bool(hybrid.get("execution_lifecycle_owner"))
        owned += dt if owner else 0
        candidate = hybrid.get("cpu_action")
        is_wait = isinstance(candidate, dict) and candidate.get("action") in {"wait", "noop", "no_op"}
        opportunity = bool(candidate and not is_wait and payload.get("proposal_valid", True))
        opportunities += int(opportunity)
        suppressed += int(hybrid.get("cpu_suppressed_by_lifecycle", owner and opportunity))
        selected += int(bool(hybrid.get("selected_action") or payload.get("action")))
        recognized += hybrid.get("visual_signatures_recognized", 0)
        if isinstance(hybrid.get("lifecycle_metrics"), dict):
            recovery = hybrid["lifecycle_metrics"]
        for record in hybrid.get("action_rejections", ()):
            rejections.add(tuple(str(record.get(key)) for key in ("observation_id", "execution_id", "text")))
        while cursor < len(timed_inputs) and timed_inputs[cursor][0] < t:
            previous_input = inputs[timed_inputs[cursor][1]][1].get("execution_id")
            cursor += 1
        dispatch = cursor < len(timed_inputs) and timed_inputs[cursor][0] < t + dt
        held = payload.get("held_state") or {}
        intentional = (payload.get("intentional_wait") or payload.get("turn_ready") is False or
                       is_wait or held.get("keys") or held.get("buttons") or
                       (payload.get("program_left_s") or 0) > 0 or (payload.get("macro_runtime") or {}).get("active"))
        owned_gap = owned_gap + dt if owner and not dispatch and not intentional else 0
        longest_owned_gap = max(longest_owned_gap, owned_gap)
        if opportunity and not intentional and not dispatch and dt <= 1.0:
            if start is None or bool(start[1]["hybrid"].get("execution_lifecycle_owner")) != owner:
                finish()
                start, neighbor = (t, payload, event), previous_input
            end = (t + dt, payload, event)
        else:
            finish()
            start = None
    finish()
    duration = sum(state_seconds.values())
    completed = [a for a in actions if a.get("state") == "completed" or a.get("status") == "complete"]
    dispatched = {p["execution_id"] for _, p in inputs if p.get("execution_id") and
                  p.get("event") in {"keydown", "mousedown", "mousemove", "wheel"}}
    return {
        "decision_count": len(decisions), "lifecycle_samples": samples,
        "lifecycle_state_seconds": dict(state_seconds) if samples else None,
        "lifecycle_state_percent": {k: round(v * 100 / duration, 2) for k, v in state_seconds.items()} if duration else None,
        "lifecycle_transitions": transitions if samples else None,
        "active_gameplay_s": state_seconds["active"] if samples else None,
        "lifecycle_owned_s": owned if samples else None,
        "longest_lifecycle_without_input_s": longest_owned_gap if samples else None,
        "cpu_suppressed_by_lifecycle": suppressed if samples else None,
        "recovery": recovery, "recognized_signatures": recognized if recovery is not None else None,
        "action_rejections": len(rejections) if samples else None,
        "cpu_opportunities": opportunities, "selected_decisions": selected,
        "physical_inputs": len(inputs) if inputs else None,
        "dispatch_rate_hz": len(inputs) / duration if duration and inputs else None,
        "dispatched_actions": len(dispatched) if inputs else None,
        "completed_actions": len(completed) if actions else None,
        "completed_without_physical_dispatch": sum(
            a.get("execution_id") not in dispatched for a in completed if a.get("execution_id")) if inputs else None,
        "starvation_intervals": gaps,
    }
