"""Checks for macro decisions, inference timing, screenshots and objectives."""
from collections import defaultdict
from math import ceil
from pathlib import Path
from statistics import median

from PIL import Image

from .priority_checks import _number


def artifact_checks(events, config, episode_paths, thresholds, result):
    def payload(event):
        return event.get("payload") or {}

    def identity(event):
        return payload(event).get("request_id") or (event.get("correlations") or {}).get("request_id")

    def report(ident, samples, bad, description, observed=None, *, warning=False):
        return result(ident, ("WARNING" if warning else "FAIL") if bad else
                      "PASS" if samples else "INSUFFICIENT_EVIDENCE",
                      description, occurrences=bad, observed=observed)

    rejected = [e for e in events if e.get("event_type") == "macro.lifecycle"
                and payload(e).get("state", payload(e).get("status")) in
                {"rejected", "expired", "validation_failed", "compilation_failed"}]
    bad = [e for e in rejected if not isinstance(payload(e).get("reason"), str)
           or payload(e)["reason"].strip().lower() in {"", "unknown", "unspecified", "rejected", "expired"}]
    yield report("F6-04", rejected, bad, "Checked rejection and expiry records for specific reasons.",
                 {"records": len(rejected), "missing_specific_reason": len(bad)})

    deadlines = {}
    for event in events:
        if event.get("event_type") in {"model.request.created", "model.inference_lifecycle"} and identity(event):
            row = payload(event)
            key = (event.get("episode_id"), identity(event))
            budget = row.get("deadline_s")
            if _number(row.get("deadline_monotonic_s")):
                deadlines[key] = ("absolute", row["deadline_monotonic_s"])
            elif _number(budget):
                deadlines[key] = ("relative", budget)

    latencies = defaultdict(list)
    seen = set()
    overruns = []
    measured_deadlines = 0
    for event in events:
        if event.get("event_type") != "model.response":
            continue
        row = payload(event)
        state = row.get("state") or row.get("status")
        latency = row.get("latency_s", row.get("inference_latency_s"))
        if state in {"cancelled", "canceled", "interrupted"} or not _number(latency) or latency < 0:
            continue
        key = (event.get("episode_id"), identity(event))
        if key[1] is not None:
            if key in seen:
                continue
            seen.add(key)
        game = event.get("game_id") or key[0] or "unknown"
        latencies[game].append(latency)
        clock, limit = deadlines.get(key, (None, None)) if key[1] else (None, None)
        arrived = row.get("response_arrived_monotonic_s")
        value = arrived if clock == "absolute" else latency
        comparable = limit is not None and _number(value)
        measured_deadlines += comparable
        if (state in {"timeout", "timed_out"} or
                (comparable and value > limit + 1e-6) or
                ("M-05" in thresholds and latency > thresholds["M-05"])):
            overruns.append(event)
    stats = {game: {"count": len(values), "median_s": median(values),
                    "p95_s": sorted(values)[ceil(0.95 * len(values)) - 1]}
             for game, values in latencies.items()}
    yield report("M-05", stats, overruns,
                 "Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.",
                 {"games": stats, "deadline_comparisons": measured_deadlines,
                  "outliers": len(overruns), "threshold_s": thresholds.get("M-05")}, warning=True)

    # Screenshot evidence is selectively retained. A retention event is not a
    # promise that the file remains in the final artifact: a later eviction is
    # an explicit, expected removal. Reconcile events chronologically and only
    # validate references still retained at episode completion.
    active_refs = {}
    intentionally_evicted = 0
    for event in events:
        event_type = event.get("event_type")
        if event_type not in {"observation.available", "legacy.observations",
                              "evidence.screenshot_retained", "evidence.screenshot_evicted"}:
            continue
        row = payload(event)
        frame_id = row.get("frame_id")
        reference = (row.get("path") if event_type in {
            "evidence.screenshot_retained", "evidence.screenshot_evicted"} else
            row.get("screenshot"))
        episode = event.get("episode_id")
        if event_type == "evidence.screenshot_evicted":
            key = (episode, frame_id) if frame_id is not None else (episode, reference)
            if active_refs.pop(key, None) is not None:
                intentionally_evicted += 1
            continue
        if not isinstance(reference, str) or not reference:
            continue
        key = (episode, frame_id) if frame_id is not None else (episode, reference)
        active_refs[key] = (event, reference)

    inspected = set()
    failures = []
    paths = episode_paths or {}
    for event, reference in active_refs.values():
        root = paths.get(event.get("episode_id"))
        if root is None:
            continue
        root = Path(root).resolve()
        path = (root / reference).resolve()
        if path in inspected:
            continue
        inspected.add(path)
        try:
            if not path.is_relative_to(root):
                raise ValueError("reference escapes episode directory")
            with Image.open(path) as image:
                image.load()
        except (OSError, ValueError, Image.DecompressionBombError):
            failures.append(event)
    yield report("F2-01", inspected, failures,
                 "Decoded screenshot references still retained at episode completion; explicit evictions are expected.",
                 {"inspected": len(inspected), "missing_or_invalid": len(failures),
                  "intentionally_evicted": intentionally_evicted,
                  "failed_references": [payload(e).get("screenshot") or payload(e).get("path")
                                        for e in failures[:12]]})

    mode = config.get("hybrid_response_mode")
    structured_objectives = (mode in {"v8.0-coaching", "v8.1-coaching"} or
        config.get("objective_reward_mode") in {"observe", "learn", "coach"})
    if mode and not structured_objectives:
        yield result("F1-01", "NOT_APPLICABLE", "Structured objectives are disabled for this response mode.")
        return
    episodes = {}
    initialized = {}
    for event in events:
        episode = event.get("episode_id")
        if not episode:
            continue
        if event.get("event_type") == "agent.decision":
            episodes.setdefault(episode, event)
        if event.get("event_type") == "strategy.objectives":
            current = payload(event).get("current") or {}
            text = (current.get("primary") or {}).get("text")
            if isinstance(text, str) and text.strip():
                initialized.setdefault(episode, event.get("elapsed_gameplay_s"))
    missing = [event for episode, event in episodes.items() if episode not in initialized]
    observed = {"first_recorded_s_by_episode": initialized, "episodes_with_decisions": len(episodes)}
    if missing and mode is None:
        yield result("F1-01", "INSUFFICIENT_EVIDENCE", "The response mode is unknown.", observed=observed)
    else:
        yield report("F1-01", initialized, missing,
                     "Checked for a nonempty committed primary objective in each recorded episode.", observed)
