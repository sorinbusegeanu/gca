"""Offline analysis for evidence archives produced by ``tools.gcastarter --debug``."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import tempfile
import zipfile
from typing import Any, Iterable, Mapping


def _events(root: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for path in sorted(root.rglob("events.jsonl")):
        with path.open(encoding="utf-8") as stream:
            for line in stream:
                try:
                    value = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(value, dict):
                    rows.append(value)
    for path in sorted(root.rglob("trace.jsonl")):
        with path.open(encoding="utf-8") as stream:
            for line in stream:
                try:
                    value = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if isinstance(value, dict):
                    rows.append(value)
    return rows


def _time(event: Mapping[str, Any]) -> float | None:
    for key in ("elapsed_s", "elapsed_gameplay_s"):
        value = event.get(key)
        if isinstance(value, (int, float)):
            return float(value)
    return None


def _payload(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("payload")
    return value if isinstance(value, Mapping) else {}


def _ids(event: Mapping[str, Any]) -> Mapping[str, Any]:
    value = event.get("correlations")
    return value if isinstance(value, Mapping) else event


def _numbers(text: str) -> list[float]:
    return [float(value.replace(",", "")) for value in
            re.findall(r"-?\d[\d,]*(?:\.\d+)?", str(text or ""))]


def _ocr(path: Path) -> str | None:
    try:
        import pytesseract
        from PIL import Image
        with Image.open(path) as image:
            return str(pytesseract.image_to_string(image))
    except Exception:
        return None


def analyze_events(events: Iterable[Mapping[str, Any]], root: Path) -> dict[str, Any]:
    events = sorted((dict(row) for row in events), key=lambda row: (
        _time(row) is None, _time(row) if _time(row) is not None else
        float(row.get("timestamp_monotonic") or 0)))
    by_request: dict[str, dict[str, Mapping[str, Any]]] = {}
    screenshots: dict[str, Mapping[str, Any]] = {}
    for event in events:
        request_id = _ids(event).get("request_id")
        if request_id:
            by_request.setdefault(str(request_id), {})[str(event.get("event_type"))] = event
        if event.get("event_type") == "observation.captured" and event.get("observation_id"):
            screenshots[str(event["observation_id"])] = event

    score_rows = []
    captured_score_request_ids = {str(_ids(event).get("request_id")) for event in events
        if event.get("event_type") == "score.extracted" and _ids(event).get("request_id")}
    evaluator = sorted((event for event in events if event.get("event_type") == "evaluator.score"),
                       key=lambda event: _time(event) or 0.0)
    for event in events:
        if event.get("event_type") not in {"gcastarter.score_observation", "score.extracted"}:
            continue
        payload = _payload(event)
        request_id = _ids(event).get("request_id") or payload.get("request_id")
        if (event.get("event_type") == "gcastarter.score_observation" and request_id and
                str(request_id) in captured_score_request_ids):
            continue
        score = payload.get("score")
        visible_text = payload.get("visible_text")
        observation_id = str(_ids(event).get("observation_id") or payload.get("observation_id") or "")
        image_event = screenshots.get(observation_id)
        image_ref = image_event.get("screenshot_ref") if image_event else None
        image_path = root / image_ref if image_ref else None
        if image_path is not None and not image_path.is_file():
            image_path = next(iter(root.rglob(Path(str(image_ref)).name)), image_path)
        ocr_text = _ocr(image_path) if image_path and image_path.is_file() else None
        evaluator_match = min(evaluator, key=lambda row: abs((_time(row) or 0.0) - (_time(event) or 0.0)),
                              default=None)
        evaluator_score = _payload(evaluator_match).get("current_score",
            _payload(evaluator_match).get("score")) if evaluator_match else None
        score_rows.append({"elapsed_s": _time(event), "observation_id": observation_id,
            "score": score, "confidence": payload.get("confidence"),
            "visible_text": visible_text, "screenshot_ref": image_ref,
            "screenshot_ocr": ocr_text,
            "screenshot_text_match": (str(visible_text).casefold() in ocr_text.casefold()
                if visible_text and ocr_text else None),
            "evaluator_score_nearest": evaluator_score,
            "evaluator_absolute_error": (abs(float(score) - float(evaluator_score))
                if isinstance(score, (int, float)) and isinstance(evaluator_score, (int, float))
                else None)})

    response_rows = []
    for request_id, related in by_request.items():
        response = related.get("vlm.response") or related.get("model.response")
        request = related.get("vlm.request") or related.get("model.request.created")
        if response is None and request is None:
            continue
        response = response or {}
        payload = _payload(response)
        status = str(payload.get("status") or payload.get("state") or "").lower()
        answer_ref = payload.get("response_ref")
        parsed = payload.get("parsed", payload.get("proposal_valid"))
        obs_id = _ids(request or response).get("observation_id")
        related_arbitrations = [event for event in events if event.get("event_type") in
            {"action.arbitration", "gamescaling.arbitration"} and
            (_payload(event).get("model_request_id") == request_id or
             _payload(event).get("observation_id") == obs_id)]
        stale_by_age = (_time(response) is not None and _time(request) is not None and
                        (_time(response) - _time(request)) > 4.0)
        stale_by_arbitration = any(_payload(event).get("model_rejection_reason") ==
            "stale_or_wrong_episode" for event in related_arbitrations)
        trace_response = related.get("model.response")
        trace_disposition = _payload(trace_response).get("proposal_disposition") if trace_response else None
        if status in {"failed", "timeout", "error"}:
            quality = "failed"
        elif (status in {"invalidated", "stale"} or
              payload.get("proposal_disposition") == "invalidated" or stale_by_age or
              stale_by_arbitration or trace_disposition == "invalidated"):
            quality = "stale"
        elif not answer_ref and not payload.get("response") and not payload.get("raw_text"):
            quality = "failed" if request and related.get("vlm.response", related.get("model.response")) else "empty"
        elif status in {"completed_empty", "empty"} or payload.get("proposal_empty") is True:
            quality = "empty"
        elif (parsed is False or payload.get("validation") is False or
              payload.get("proposal_valid") is False or any(
                  _payload(event).get("model_rejection_reason") in
                  {"input_validation_failed", "multiple_actions"} for event in related_arbitrations)):
            quality = "invalid"
        else:
            quality = "valid"
        arb = related_arbitrations
        proposal_selected = any(
            (_payload(row).get("model_request_id") == request_id and
             _payload(row).get("selected_source") in {"gamescaling", "codex_app_server", "qwen"}) or
            (_payload(row).get("selected") is True and
             _payload(row).get("candidate_source") in {"gamescaling", "codex_app_server", "qwen"})
            for row in arb)
        response_rows.append({"request_id": request_id, "observation_id": obs_id,
            "request_type": _payload(request).get("request_type") if request else None,
            "quality": quality, "proposal_selected": proposal_selected,
            "proposal_executed": False,
            "prompt_ref": _payload(request).get("prompt_ref") if request else None,
            "response_ref": answer_ref,
            "screenshot_refs": _payload(request).get("screenshot_refs", []) if request else []})

    action_rows = [event for event in events if event.get("event_type") in
        {"action.execution", "action.execution_feedback"} and
        _payload(event).get("state") == "completed"]
    strategy_rows = [event for event in events if event.get("event_type") == "gcastarter.adaptive_strategy"]
    arbitration_by_observation = {str(_payload(event).get("observation_id") or
        event.get("observation_id")): _payload(event) for event in events
        if event.get("event_type") == "action.arbitration"}
    confirmed_execution_observations = {str(_payload(event).get("pre_action_observation_id") or
        _payload(event).get("observation_id") or _ids(event).get("observation_id"))
        for event in action_rows}
    executed_request_ids = {str(arbitration.get("model_request_id"))
        for observation_id, arbitration in arbitration_by_observation.items()
        if observation_id in confirmed_execution_observations and arbitration.get("model_request_id")
        and arbitration.get("selected_source") in {"gamescaling", "codex_app_server", "qwen"}}
    for response in response_rows:
        response["proposal_executed"] = response["request_id"] in executed_request_ids
    score_curve = []
    for event in evaluator:
        payload = _payload(event)
        value = payload.get("current_score", payload.get("score"))
        if isinstance(value, (int, float)):
            score_curve.append((_time(event) or 0.0, float(value)))
    gains: dict[str, dict[str, float]] = {}
    ambiguous = []
    positive = 0
    for (before_t, before), (after_t, after) in zip(score_curve, score_curve[1:]):
        delta = after - before
        if delta <= 0:
            continue
        positive += 1
        actions = [event for event in action_rows if before_t < (_time(event) or -1) <= after_t]
        source_set = {str(_payload(event).get("controller_id") or "unknown") for event in actions}
        strategies = set()
        for action_event in actions:
            payload = _payload(action_event)
            obs_id = (_ids(action_event).get("pre_action_observation_id") or
                payload.get("pre_action_observation_id") or _ids(action_event).get("observation_id") or
                payload.get("observation_id"))
            arbitration = arbitration_by_observation.get(str(obs_id), {})
            if arbitration.get("strategy"):
                strategies.add(str(arbitration["strategy"]))
        if len(source_set) == 1 and len(strategies) <= 1 and actions:
            dimensions = list(source_set) + [f"agent57:{strategy}" for strategy in strategies]
            for source in dimensions:
                row = gains.setdefault(source, {"positive_reward_count": 0,
                    "attributed_score_gain": 0.0})
                row["positive_reward_count"] += 1
                row["attributed_score_gain"] += delta
        else:
            ambiguous.append({"from_s": before_t, "to_s": after_t, "score_delta": delta,
                "candidate_sources": sorted(source_set), "candidate_strategies": sorted(strategies),
                "confirmed_action_count": len(actions)})

    strategy_selections = sorted((row for row in strategy_rows
        if _payload(row).get("state") == "selected" and _time(row) is not None), key=lambda row: _time(row) or 0)
    strategy_intervals = []
    game_end = max((_time(row) or 0.0 for row in events), default=0.0)
    for index, selected in enumerate(strategy_selections):
        start = float(_time(selected) or 0.0)
        end = float(_time(strategy_selections[index + 1]) if index + 1 < len(strategy_selections)
                    else game_end)
        strategy = str(_payload(selected).get("strategy") or "unknown")
        strategy_intervals.append({"strategy": strategy, "start_s": start, "end_s": end,
            "confirmed_actions": sum(1 for action in action_rows if start <= (_time(action) or -1) < end
                and arbitration_by_observation.get(str(_ids(action).get("pre_action_observation_id") or
                    _payload(action).get("pre_action_observation_id") or
                    _payload(action).get("observation_id")), {}).get("strategy") == strategy)})

    screenshot_compared = [row for row in score_rows if row["screenshot_text_match"] is not None]
    evaluator_compared = [row["evaluator_absolute_error"] for row in score_rows
                          if row["evaluator_absolute_error"] is not None]
    return {"score_extraction_quality": {"readings": score_rows,
            "comparable_to_screenshot_ocr": len(screenshot_compared),
            "screenshot_text_match_rate": (sum(row["screenshot_text_match"] is True
                for row in screenshot_compared) / len(screenshot_compared)
                if screenshot_compared else None),
            "comparable_to_evaluator": len(evaluator_compared),
            "evaluator_mean_absolute_error": (sum(evaluator_compared) / len(evaluator_compared)
                if evaluator_compared else None)},
        "vlm_response_quality": {"responses": response_rows,
            "counts": {key: sum(row["quality"] == key for row in response_rows)
                       for key in ("valid", "invalid", "empty", "stale", "failed")}},
        "gameplay_contribution": {"positive_reward_frequency": positive,
            "attributed_gains_by_source": gains, "strategy_intervals": strategy_intervals,
            "ambiguous_attribution": ambiguous}}


def analyze_path(source: Path) -> dict[str, Any]:
    source = Path(source)
    if source.is_file() and zipfile.is_zipfile(source):
        with tempfile.TemporaryDirectory(prefix="gcastarter-analysis-") as directory:
            with zipfile.ZipFile(source) as archive:
                archive.extractall(directory)
            root = Path(directory)
            return analyze_events(_events(root), root)
    return analyze_events(_events(source), source)


def _render(report: Mapping[str, Any]) -> str:
    lines = ["# GCA Starter offline gameplay analysis", "",
        "## Score extraction quality", "",
        f"Readings: {len(report['score_extraction_quality']['readings'])}; "
        f"screenshot OCR comparisons: {report['score_extraction_quality']['comparable_to_screenshot_ocr']}; "
        f"screenshot text match rate: {report['score_extraction_quality']['screenshot_text_match_rate']}; "
        f"evaluator comparisons: {report['score_extraction_quality']['comparable_to_evaluator']}; "
        f"evaluator MAE: {report['score_extraction_quality']['evaluator_mean_absolute_error']}.", "",
        "## VLM response quality", "",
        "Counts: " + ", ".join(f"{key}={value}" for key, value in
            report["vlm_response_quality"]["counts"].items()), "",
        "Responses retain their prompt, response and screenshot references in the JSON report.", "",
        "## Gameplay contribution", "",
        f"Positive reward intervals: {report['gameplay_contribution']['positive_reward_frequency']}.", "",
        "Attributed gains: " + json.dumps(report["gameplay_contribution"]["attributed_gains_by_source"],
            sort_keys=True), "",
        f"Ambiguous intervals: {len(report['gameplay_contribution']['ambiguous_attribution'])}.", ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="debug directory or gcastarter_debug.zip")
    parser.add_argument("--output", type=Path, help="report JSON path (Markdown is written beside it)")
    args = parser.parse_args(argv)
    report = analyze_path(args.source)
    output = args.output or (args.source.with_suffix(".analysis.json")
        if args.source.is_file() else args.source / "analysis.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output.with_suffix(".md").write_text(_render(report), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
