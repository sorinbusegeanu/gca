"""Decision and executor evidence shared by ABTI reports and checks."""
from collections import Counter


def episode_runtime(events, *, minimum_gap_s=8.0):
    decisions = []
    inputs = []
    actions = []
    action_feedback = []
    execution_records = []
    score_samples = []
    reward_by_execution_type = {}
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
            execution_records.append((payload, event))
        elif kind == "action.execution_feedback":
            action_feedback.append(payload)
            execution_records.append((payload, event))
        elif kind == "evaluator.score":
            reading = payload.get("reading") if isinstance(payload.get("reading"), dict) else {}
            value = reading.get("value", payload.get("best"))
            if isinstance(elapsed, (int, float)) and isinstance(value, (int, float)):
                score_samples.append((float(elapsed), float(value)))
        elif kind == "reward.execution_feedback":
            execution_type = str(payload.get("execution_type") or "unknown")
            bucket = reward_by_execution_type.setdefault(execution_type,
                {"events": 0, "beneficial": 0, "detrimental": 0, "reward_sum": 0.0})
            bucket["events"] += 1
            classification = payload.get("classification")
            if classification in {"beneficial", "detrimental"}:
                bucket[classification] += 1
            reward_value = payload.get("reward")
            if isinstance(reward_value, (int, float)):
                bucket["reward_sum"] += float(reward_value)
    decisions.sort(key=lambda row: row[0])
    selected_action_decisions = sum(
        1 for _elapsed, payload, _event in decisions
        if isinstance(payload.get("action"), dict) and
        payload["action"].get("tool", payload["action"].get("action")) not in {None, "skip"})
    physical_inputs = [(t, payload) for t, payload in inputs
        if str(payload.get("event", "")).lower() in
        {"keydown", "mousedown", "mousemove", "wheel"} and
        isinstance(t, (int, float))]
    timed_inputs = sorted((t, i) for i, (t, _) in enumerate(physical_inputs))
    state_seconds = Counter()
    transitions = owned = suppressed = opportunities = samples = selected = recognized = 0
    owner_samples = 0
    last_state = None
    lifecycle_timeline = []
    recovery = None
    rejections = set()
    gaps = []
    start = end = neighbor = None
    longest_owned_gap = owned_gap = 0.0
    cursor = 0

    def finish():
        if start is not None and end[0] - start[0] >= minimum_gap_s:
            first, last = start[2], end[2]
            first_hybrid = first["payload"].get("hybrid") or {}
            gaps.append({
                "game_id": first.get("game_id"), "start_s": start[0], "end_s": end[0],
                "duration_s": round(end[0] - start[0], 3),
                "first_observation_id": first["payload"].get("observation_id") or
                    f"{first.get('episode_id')}:{first['payload'].get('step')}",
                "last_observation_id": last["payload"].get("observation_id") or
                    f"{last.get('episode_id')}:{last['payload'].get('step')}",
                "preceding_execution_id": neighbor,
                "event": first, "lifecycle_owned": bool(
                    first_hybrid.get("execution_lifecycle_owner") or
                    first["payload"].get("execution_lifecycle_owner")),
            })

    previous_input = None
    for index, (t, payload, event) in enumerate(decisions):
        hybrid = payload.get("hybrid") or {}
        lifecycle = hybrid.get("lifecycle") or {}
        state = lifecycle.get("state") or payload.get("lifecycle_state")
        dt = max(0, decisions[index + 1][0] - t) if index + 1 < len(decisions) else 0
        if state:
            samples += 1
            state_seconds[state] += dt
            transitions += int(bool(lifecycle.get("transition")) or last_state is not None and last_state != state)
            last_state = state
            lifecycle_timeline.append((t, state))
        owner_value = hybrid.get("execution_lifecycle_owner") or payload.get(
            "execution_lifecycle_owner")
        owner = bool(owner_value)
        owner_samples += int(
            hybrid.get("execution_lifecycle_owner") is not None or
            payload.get("execution_lifecycle_owner") is not None)
        owned += dt if owner else 0
        candidate = (hybrid.get("cpu_action") or payload.get("action") or
                     next(iter(payload.get("executed_actions", ())), None))
        is_wait = isinstance(candidate, dict) and candidate.get(
            "action", candidate.get("tool")) in {"wait", "noop", "no_op", "skip"}
        execution_mode = str(hybrid.get("selected_execution_mode") or "cpu")
        opportunity = bool(candidate and not is_wait and payload.get("proposal_valid", True)
            and execution_mode in {"cpu", "unknown"})
        opportunities += int(opportunity)
        suppressed += int(hybrid.get("cpu_suppressed_by_lifecycle", owner and opportunity))
        selected += int(bool(hybrid.get("selected_action") or payload.get("action")))
        recognized += hybrid.get("visual_signatures_recognized", 0)
        if isinstance(hybrid.get("lifecycle_metrics"), dict):
            recovery = hybrid["lifecycle_metrics"]
        for record in hybrid.get("action_rejections", ()):
            rejections.add(tuple(str(record.get(key)) for key in ("observation_id", "execution_id", "text")))
        while cursor < len(timed_inputs) and timed_inputs[cursor][0] < t:
            previous_input = physical_inputs[timed_inputs[cursor][1]][1].get("execution_id")
            cursor += 1
        dispatch = cursor < len(timed_inputs) and timed_inputs[cursor][0] < t + dt
        held = payload.get("held_state") or {}
        held_confirmed = (payload.get("held_state_confirmed") is True or
                          held.get("confirmed") is True)
        intentional = (payload.get("intentional_wait") or payload.get("turn_ready") is False or
                       is_wait or held_confirmed and (held.get("keys") or held.get("buttons")) or
                       (payload.get("program_left_s") or 0) > 0 or (payload.get("macro_runtime") or {}).get("active"))
        owned_gap = owned_gap + dt if owner and not dispatch and not intentional else 0
        longest_owned_gap = max(longest_owned_gap, owned_gap)
        if opportunity and not intentional and not dispatch and dt <= 1.0:
            start_hybrid = (start[1].get("hybrid") or {}) if start is not None else {}
            if start is None or bool(start_hybrid.get("execution_lifecycle_owner")) != owner:
                finish()
                start, neighbor = (t, payload, event), previous_input
            end = (t + dt, payload, event)
        else:
            finish()
            start = None
    finish()
    duration = sum(state_seconds.values())
    completed_programs = [a for a in actions if a.get("state") == "completed" or a.get("status") == "complete"]
    feedback_records = [(row, event) for row, event in execution_records
        if event.get("event_type") == "action.execution_feedback"]
    selected_execution_ids = set()
    for _time, payload, event in decisions:
        for identity in (payload.get("execution_id"), payload.get("parent_execution_id"),
                         (event.get("correlations") or {}).get("execution_id")):
            if identity:
                selected_execution_ids.add(str(identity))
    completed_execution_ids = set()
    for row, event in execution_records:
        if str(row.get("state") or row.get("status") or "").casefold() not in {
                "completed", "complete"}:
            continue
        correlations = event.get("correlations")
        correlations = correlations if isinstance(correlations, dict) else {}
        identity = row.get("execution_id") or correlations.get("execution_id")
        if identity is not None and str(identity).strip():
            completed_execution_ids.add(str(identity))
    action_completion_source = feedback_records if action_feedback else [
        (row, event) for row, event in execution_records
        if event.get("event_type") == "action.execution"]
    completed_action_ids = set()
    for row, event in action_completion_source:
        if str(row.get("state") or row.get("status") or "").casefold() not in {
                "completed", "complete"}:
            continue
        correlations = event.get("correlations")
        correlations = correlations if isinstance(correlations, dict) else {}
        identity = row.get("execution_id") or correlations.get("execution_id")
        if identity is not None and str(identity).strip():
            completed_action_ids.add(str(identity))
    physical_execution_ids = {str(payload["execution_id"]) for _, payload in physical_inputs
                              if payload.get("execution_id")}
    physical_identity_aliases = set(physical_execution_ids)
    for _time, payload in physical_inputs:
        if payload.get("parent_execution_id"):
            physical_identity_aliases.add(str(payload["parent_execution_id"]))
    unmatched_completed_execution_ids = set()
    completed_without_physical_dispatch_ids = set()
    for row, event in execution_records:
        if row.get("state", row.get("status")) not in {"completed", "complete"}:
            continue
        identity = row.get("execution_id")
        if not identity:
            continue
        identity = str(identity)
        aliases = {identity}
        if row.get("parent_execution_id"):
            aliases.add(str(row["parent_execution_id"]))
        correlations = event.get("correlations") or {}
        if correlations.get("execution_id"):
            aliases.add(str(correlations["execution_id"]))
        if selected_execution_ids and not aliases.intersection(selected_execution_ids):
            unmatched_completed_execution_ids.add(identity)
        if physical_identity_aliases and not aliases.intersection(physical_identity_aliases):
            completed_without_physical_dispatch_ids.add(identity)
    cancelled = [a for a in action_feedback if a.get("state") in {"cancelled", "canceled", "interrupted"}]
    held_since = {}
    held_input_seconds = 0.0
    final_elapsed = max((row[0] for row in decisions), default=0.0)
    for elapsed, payload in sorted(((t, p) for t, p in inputs if isinstance(t, (int, float))),
                                  key=lambda row: row[0]):
        event = str(payload.get("event") or "").lower()
        control = str(payload.get("key") or payload.get("button") or "")
        if not control:
            continue
        identity = (str(payload.get("input_type") or ("mouse" if "mouse" in event else "key")), control)
        if event in {"keydown", "mousedown"}:
            held_since.setdefault(identity, float(elapsed))
        elif event in {"keyup", "mouseup"}:
            started = held_since.pop(identity, None)
            if started is not None:
                held_input_seconds += max(0.0, float(elapsed) - started)
    held_input_seconds += sum(max(0.0, final_elapsed - started) for started in held_since.values())
    dispatched = {p["execution_id"] for _, p in physical_inputs if p.get("execution_id")}
    first_dispatch_by_execution = {}
    for elapsed, payload in physical_inputs:
        identity = (payload.get("execution_id") or payload.get("parent_execution_id") or
                    payload.get("physical_dispatch_id") or payload.get("event_id") or id(payload))
        first_dispatch_by_execution[str(identity)] = min(
            float(elapsed), first_dispatch_by_execution.get(str(identity), float(elapsed)))
    dispatch_times = sorted(first_dispatch_by_execution.values())
    dispatch_intervals = [right - left for left, right in zip(dispatch_times, dispatch_times[1:])]
    lifecycle_timeline.sort()
    first_active = next((t for t, state in lifecycle_timeline if state == "active"), None)
    death_count = sum(1 for (_, before), (_, after) in zip(lifecycle_timeline, lifecycle_timeline[1:])
                      if before == "active" and after == "failure")
    restart_delays = []
    for index, (t, state) in enumerate(lifecycle_timeline):
        if state == "failure":
            resumed = next((next_t for next_t, next_state in lifecycle_timeline[index + 1:]
                            if next_state == "active"), None)
            if resumed is not None:
                restart_delays.append(resumed - t)
    score_samples.sort()
    score_resets = [{"time_s": t, "from": before, "to": current}
                    for (_, before), (t, current) in zip(score_samples, score_samples[1:])
                    if current < before]
    score_delta = score_samples[-1][1] - score_samples[0][1] if len(score_samples) >= 2 else None
    for bucket in reward_by_execution_type.values():
        bucket["mean_reward"] = bucket["reward_sum"] / bucket["events"] if bucket["events"] else None
        del bucket["reward_sum"]
    return {
        "decision_count": len(decisions), "lifecycle_samples": samples,
        "lifecycle_owner_samples": owner_samples,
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
        "physical_dispatch_events": len(physical_inputs),
        "physical_dispatch_interval_mean_s": (
            sum(dispatch_intervals) / len(dispatch_intervals) if dispatch_intervals else None),
        "physical_action_dispatches": len(first_dispatch_by_execution),
        "held_input_control_s": held_input_seconds if inputs else None,
        "dispatch_rate_hz": len(inputs) / duration if duration and inputs else None,
        "dispatched_actions": len(dispatched) if inputs else None,
        "selected_action_decisions": selected_action_decisions if decisions else None,
        "completed_actions": len(completed_action_ids) if execution_records else None,
        "completed_programs": len(completed_programs) if actions else None,
        "selected_execution_ids": sorted(selected_execution_ids),
        "completed_execution_ids": sorted(completed_execution_ids),
        "physical_execution_ids": sorted(physical_execution_ids),
        "unmatched_completed_execution_ids": sorted(unmatched_completed_execution_ids),
        "completed_without_physical_dispatch_ids": sorted(completed_without_physical_dispatch_ids),
        "cancelled_actions": len(cancelled) if action_feedback else
                             sum(a.get("state") in {"cancelled", "canceled"} for a in actions) if actions else None,
        "completed_without_physical_dispatch": sum(
            a.get("execution_id") not in dispatched for a in completed_programs if a.get("execution_id")) if inputs else None,
        "time_to_first_active_s": first_active,
        "death_count": death_count if samples else None,
        "restart_latency_mean_s": sum(restart_delays) / len(restart_delays) if restart_delays else None,
        "restart_count": len(restart_delays),
        "score_reset_count": len(score_resets), "score_resets": score_resets,
        "score_gained_per_active_second": score_delta / state_seconds["active"]
            if score_delta is not None and state_seconds["active"] > 0 else None,
        "objective_rewards_by_execution_type": reward_by_execution_type,
        "starvation_intervals": gaps,
    }
