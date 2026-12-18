from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator

from .client import request_completion, response_text
from .prompts import _image_item


JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "intention_alignment": {"type": "integer", "minimum": 1, "maximum": 5},
        "spatial_accuracy": {"type": "integer", "minimum": 1, "maximum": 5},
        "press_hold_release": {"type": "integer", "minimum": 1, "maximum": 5},
        "recovery": {"type": "integer", "minimum": 1, "maximum": 5},
        "reason": {"type": "string"},
    },
    "required": ["intention_alignment", "spatial_accuracy", "press_hold_release", "recovery", "reason"],
    "additionalProperties": False,
}


def _validated_assessment(value: Any) -> dict[str, Any]:
    Draft202012Validator(JUDGE_SCHEMA).validate(value)
    return value


def assess_with_vision_model(
    scenario: dict[str, Any], action: dict[str, Any] | None, dataset_root: str | Path, *,
    endpoint: str, model: str, system_prompt: str, timeout_s: float,
    backend: str = "openai_compatible", effort: str = "medium", client: Any = None,
) -> tuple[dict[str, Any], float, dict[str, Any]]:
    root = Path(dataset_root)
    content: list[dict[str, Any]] = [{"type": "text", "text": "Recent executed observations and actions:"}]
    for pair in scenario.get("history", [])[-5:]:
        content.extend([
            {"type": "text", "text": json.dumps({"elapsed_s": pair.get("elapsed_s"), "executed_action": pair["action"]})},
            _image_item(root / pair["screenshot"]),
        ])
    content.extend([
        {"type": "text", "text": json.dumps({
            "game": scenario["game_name"], "rules": scenario["game_rules"], "controls": scenario["controls"],
            "expected_intention": scenario["expected_intention"],
            "acceptable_actions": scenario["acceptable_actions"],
            "candidate_action": action,
            "request": "Assess whether this candidate follows the expected intention, targets the visible object accurately, uses press/hold/release appropriately, and recovers from ineffective history. Cite visible evidence briefly.",
        }, ensure_ascii=False)},
        _image_item(root / scenario["screenshot"]),
    ])
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": content}]
    if backend == "codex_app_server":
        if client is None:
            from agents.codex_app_server import CodexAppServerBackend

            client = CodexAppServerBackend(model=model, effort=effort, timeout_s=timeout_s)
        image_paths = [root / pair["screenshot"] for pair in scenario.get("history", [])[-5:]]
        image_paths.append(root / scenario["screenshot"])
        prompt_parts = []
        image_index = 0
        for item in content:
            if item["type"] == "text":
                prompt_parts.append(item["text"])
            else:
                image_index += 1
                prompt_parts.append(f"[Screenshot {image_index} attached]")
        prompt = "\n".join(prompt_parts)
        client.start_episode(system_prompt=system_prompt)
        result, latency = client.run_structured(prompt=prompt, image_paths=image_paths, schema=JUDGE_SCHEMA)
        return _validated_assessment(result["parsed"]), latency, result

    response, latency = request_completion(
        endpoint=endpoint, model=model, messages=messages, schema=JUDGE_SCHEMA,
        temperature=0.0, max_tokens=256, reasoning="off", timeout_s=timeout_s,
    )
    return _validated_assessment(json.loads(response_text(response))), latency, response

