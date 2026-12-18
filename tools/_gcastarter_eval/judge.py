from __future__ import annotations

import json
from pathlib import Path
from typing import Any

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


def assess_with_vision_model(
    scenario: dict[str, Any], action: dict[str, Any] | None, dataset_root: str | Path, *,
    endpoint: str, model: str, system_prompt: str, timeout_s: float,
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
    response, latency = request_completion(
        endpoint=endpoint, model=model, messages=messages, schema=JUDGE_SCHEMA,
        temperature=0.0, max_tokens=256, reasoning="off", timeout_s=timeout_s,
    )
    return json.loads(response_text(response)), latency, response

