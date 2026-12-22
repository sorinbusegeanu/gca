"""Training-only consolidation of transferable GCA Starter strategic advice."""

from __future__ import annotations

import argparse
import asyncio
import inspect
import json
import os
from pathlib import Path
from typing import Any, Mapping

from agents._gcastarter.strategic_memory import (
    DEFAULT_MEMORY_PATH, add_transferable_lessons, load_memory)


SYSTEM_PROMPT = (
    "You consolidate strategic lessons across unfamiliar games for GCA. Return only the requested "
    "memory schema. The memory is transferable advice, never executable gameplay instructions.")
MEMORY_SCHEMA = {"type": "object", "properties": {"lessons": {
    "type": "array", "maxItems": 32, "items": {"type": "string", "minLength": 1}}},
    "required": ["lessons"], "additionalProperties": False}


def _strategic_system_prompts() -> list[str]:
    root = Path(__file__).resolve().parents[1] / "agents/_gcastarter/prompt_profiles"
    prompts = []
    for path in sorted(root.glob("strategic_scripts_v2_v*.json")):
        value = json.loads(path.read_text(encoding="utf-8"))
        prompt = value.get("system_prompt")
        if isinstance(prompt, str) and prompt.strip():
            prompts.append(prompt)
    return prompts


def _episode_evidence(trace_path: Path) -> tuple[str, str, list[dict[str, Any]]]:
    game_id = "unknown"
    latest_findings = ""
    outcomes: list[dict[str, Any]] = []
    with Path(trace_path).open(encoding="utf-8") as stream:
        for line in stream:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(event, Mapping):
                continue
            if event.get("record_type") == "trace.header":
                game_id = str(event.get("game_id") or game_id)
            payload = event.get("payload")
            if not isinstance(payload, Mapping):
                continue
            if event.get("event_type") == "gcastarter.strategic_scripts":
                findings = payload.get("findings")
                if isinstance(findings, str) and findings.strip():
                    latest_findings = findings.strip()
            if event.get("event_type") in {
                    "gcastarter.script_arbitration", "gcastarter.script_execution",
                    "gcastarter.score_observation", "evaluator.score",
                    "action.execution_feedback"}:
                row = {key: payload[key] for key in (
                    "script_id", "selected_source", "physical_execution_status",
                    "execution_status", "visual_response", "reward", "t",
                    "score", "raw_score", "normalized_score", "confidence",
                    "evidence_verified", "status", "reason")
                    if key in payload}
                if row:
                    outcomes.append(row)
    return game_id, latest_findings, outcomes[-100:]


async def consolidate_training_episode(trace_path: Path, client: Any, *,
                                       memory_path: Path = DEFAULT_MEMORY_PATH
                                       ) -> dict[str, Any]:
    """Review one completed training game's findings/outcomes and update shared advice."""
    game_id, findings, outcomes = _episode_evidence(Path(trace_path))
    if not findings:
        return {"status": "no_findings", "game_id": game_id,
            "findings_count": 0, "outcome_count": len(outcomes), "events": []}
    previous = load_memory(Path(memory_path))
    system_prompts = _strategic_system_prompts()
    prompt = (
        "Review the completed training game's cumulative findings and observed outcomes. Propose only "
        "transferable gameplay lessons that add substantive information not already covered by either "
        "the strategic system prompt principles below or the existing cross-game memory. Do not restate or paraphrase either "
        "source. Prefer a concrete mechanic, conditional strategy or repeatable outcome supported by this "
        "game. Do not include game-specific names, keys, coordinates, script IDs or executable steps. "
        "Return an empty lessons list when the evidence adds nothing new.\n\n"
        f"Strategic system prompt principles (already supplied to every strategic gameplay request):\n"
        f"{json.dumps(system_prompts, ensure_ascii=False)}\n\n"
        f"Training game: {game_id}\n\nExisting transferable memory:\n{previous or '(empty)'}\n\n"
        f"Accumulated strategic findings (max 300 words):\n{findings}\n\n"
        f"Observed gameplay outcomes:\n{json.dumps(outcomes, ensure_ascii=False, separators=(',', ':'))}")
    result = client.run_structured(prompt=prompt, image_paths=[], schema=MEMORY_SCHEMA)
    if inspect.isawaitable(result):
        result = await result
    payload, latency = result
    parsed = payload.get("parsed", payload) if isinstance(payload, Mapping) else None
    lessons = parsed.get("lessons") if isinstance(parsed, Mapping) else None
    if not isinstance(lessons, list) or any(not isinstance(item, str) for item in lessons):
        raise ValueError("training memory response must contain a lessons array of strings")
    update = add_transferable_lessons(Path(memory_path), lessons,
        system_prompts=system_prompts, max_words=1200)
    updated = str(update["memory"])
    return {"status": "updated" if update["added_lessons"] else "no_new_knowledge",
        "game_id": game_id,
        "findings_count": 1, "outcome_count": len(outcomes),
        "new_lessons_count": len(update["added_lessons"]),
        "duplicate_lessons_count": len(update["duplicate_lessons"]),
        "memory_word_count": len(updated.split()), "latency_s": float(latency)}


def _make_client(args):
    if args.backend == "codex_app_server":
        from agents.codex_app_server import CodexAppServerBackend
        client = CodexAppServerBackend(model=args.model, effort=args.reasoning,
                                       timeout_s=args.timeout_s)
        client.start_episode(system_prompt=SYSTEM_PROMPT)
        return client
    from agents.gamescaling import GameScalingProposalClient
    client = GameScalingProposalClient(base_url=args.endpoint, model=args.model,
        api_key=os.environ.get("GAMESCALING_API_KEY") or os.environ.get("MODEL_API_KEY"),
        max_tokens=2048, timeout_s=args.timeout_s, history_len=0, reasoning=True,
        reasoning_effort=args.reasoning)
    client.system_prompt = SYSTEM_PROMPT
    return client


async def _close_client(client: Any) -> None:
    close = getattr(client, "close", None)
    if close is None:
        return
    result = close()
    if inspect.isawaitable(result):
        await result


async def _main_async(args) -> int:
    _game_id, findings, _outcomes = _episode_evidence(args.trace)
    if not findings:
        result = await consolidate_training_episode(args.trace, None,
            memory_path=args.memory)
        if args.report:
            report = Path(args.report)
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 0
    client = _make_client(args)
    try:
        result = await consolidate_training_episode(args.trace, client,
            memory_path=args.memory)
        result["events"] = [
            {"event_type": "gcastarter.strategic_memory",
             "payload": {"status": "review_started"}},
            {"event_type": "gcastarter.strategic_memory",
             "payload": {"status": result["status"],
                 "word_count": result["memory_word_count"],
                 "new_lessons_count": result["new_lessons_count"]}},
        ]
        if args.report:
            report = Path(args.report)
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, sort_keys=True))
        return 0
    finally:
        await _close_client(client)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, required=True)
    parser.add_argument("--memory", type=Path, default=DEFAULT_MEMORY_PATH)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--backend", choices=("codex_app_server", "gamescaling"),
                        default="codex_app_server")
    parser.add_argument("--model", default="gpt-6-luna")
    parser.add_argument("--endpoint", default=os.environ.get("MODEL_API_URL",
                        "http://127.0.0.1:8000/v1"))
    parser.add_argument("--reasoning", default="medium")
    parser.add_argument("--timeout-s", type=float, default=120.0)
    args = parser.parse_args(argv)
    try:
        return asyncio.run(_main_async(args))
    except Exception as exc:
        print(f"training memory consolidation failed: {type(exc).__name__}: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
