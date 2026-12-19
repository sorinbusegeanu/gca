"""Offline evaluation helpers for strategic guidance to NotebookExplorer."""

from __future__ import annotations

import json
import hashlib
import shutil
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from agents.gcastarter import NotebookExplorer


STRATEGIC_MODEL = "gpt-6-luna"
STRATEGIC_EFFORT = "medium"
STRATEGIC_PROVIDER = "codex_app_server"
STRATEGIC_SYSTEM_PROMPT = (
    "You are a strategic gameplay analyst. Your objective is to improve the score "
    "achieved by a CPU exploration agent. Return only the complete JSON configuration."
)
STRATEGIC_PROMPT_TEMPLATE = """You are a strategic gameplay analyst. Your objective is to improve the score achieved by a CPU exploration agent.

Game rules:
{game_rules}

Controls:
{controls}

Current CPU exploration configuration:
{cpu_configuration}

Review the supplied screenshots, executed actions, exploration statistics and score progression from the last 30 seconds.

Identify which behaviours appear productive and which appear ineffective.

Propose an updated exploration space that increases the likelihood of productive gameplay.

Consider:
- Useful individual keys and key combinations.
- Useful mouse targeting regions.
- Movement combined with firing or interaction.
- Action persistence.
- Exploration frequency.

Base your recommendations on the supplied gameplay evidence and game rules.

The CPU supports these arm types:
- idle: []
- keys: [key, ...]
- click: [normalized_x, normalized_y]
- fire: [normalized_x, normalized_y]
- firekey: [normalized_x, normalized_y, key]

Return the complete recommended exploration configuration using the required JSON schema."""

STRATEGIC_JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "quality": {"type": "integer", "minimum": 0, "maximum": 3},
        "rule_consistency": {"type": "integer", "minimum": 0, "maximum": 3},
        "gameplay_relevance": {"type": "integer", "minimum": 0, "maximum": 3},
        "score_improvement_potential": {"type": "integer", "minimum": 0, "maximum": 3},
        "evidence_support": {"type": "integer", "minimum": 0, "maximum": 3},
        "reason": {"type": "string"},
    },
    "required": ["quality", "rule_consistency", "gameplay_relevance",
                 "score_improvement_potential", "evidence_support", "reason"],
    "additionalProperties": False,
}


def _explorer_for(scenario: Mapping[str, Any]) -> NotebookExplorer:
    explorer = NotebookExplorer()
    explorer.reset_game({"controls": scenario["controls"], "description": scenario["game_rules"]})
    return explorer


def _supported_keys(explorer: NotebookExplorer) -> list[str]:
    return explorer.brief["keys"] or ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"]


def exploration_schema(scenario: Mapping[str, Any]) -> dict[str, Any]:
    explorer = _explorer_for(scenario)
    keys = _supported_keys(explorer)
    arms: list[dict[str, Any]] = [
        {"type": "array", "prefixItems": [{"type": "string", "enum": ["idle"]},
             {"type": "array", "items": {"type": "string"}, "maxItems": 0}],
         "items": {"type": "string"},
         "minItems": 2, "maxItems": 2},
        {"type": "array", "prefixItems": [{"type": "string", "enum": ["keys"]},
             {"type": "array", "items": {"type": "string", "enum": keys}, "minItems": 1}],
         "items": {"type": "string"},
         "minItems": 2, "maxItems": 2},
    ]
    if explorer.brief["mouse"]:
        point = {"type": "number", "minimum": 0, "maximum": 1}
        arms.append({"type": "array", "prefixItems": [{"type": "string", "enum": ["click"]},
                     {"type": "array", "prefixItems": [point, point], "items": {"type": "number"}, "minItems": 2, "maxItems": 2}],
                     "items": {"type": "string"},
                     "minItems": 2, "maxItems": 2})
        if explorer.brief["fire"]:
            arms.append({"type": "array", "prefixItems": [{"type": "string", "enum": ["fire"]},
                         {"type": "array", "prefixItems": [point, point], "items": {"type": "number"}, "minItems": 2, "maxItems": 2}],
                         "items": {"type": "string"},
                         "minItems": 2, "maxItems": 2})
            arms.append({"type": "array", "prefixItems": [{"type": "string", "enum": ["firekey"]},
                         {"type": "array", "prefixItems": [point, point,
                          {"type": "string", "enum": keys}], "items": {"type": "number"}, "minItems": 3, "maxItems": 3}],
                         "items": {"type": "string"},
                         "minItems": 2, "maxItems": 2})
    return {
        "type": "object",
        "properties": {
            "arms": {"type": "array", "items": {"anyOf": arms}, "minItems": 1},
            "arm_persistence_cycles": {"type": "integer", "minimum": 1},
            "exploration_probability": {"type": "number", "minimum": 0, "maximum": 1},
        },
        "required": ["arms", "arm_persistence_cycles", "exploration_probability"],
        "additionalProperties": False,
    }


def to_cpu_arm(value: Any) -> tuple[Any, ...]:
    """Convert the documented JSON arm representation to NotebookExplorer tuples."""
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError("Each arm must be [type, arguments]")
    kind, arguments = value
    if not isinstance(arguments, (list, tuple)):
        raise ValueError("Arm arguments must be an array")
    if kind == "idle" and not arguments:
        return ("idle",)
    if kind == "keys":
        return ("keys", tuple(arguments))
    if kind in {"click", "fire", "firekey"}:
        return (kind, tuple(arguments))
    raise ValueError(f"Unsupported NotebookExplorer arm type: {kind!r}")


def cpu_arm_to_json(arm: tuple[Any, ...]) -> list[Any]:
    if arm == ("idle",):
        return ["idle", []]
    return [arm[0], list(arm[1])]


def validate_exploration_response(raw: str | Mapping[str, Any], scenario: Mapping[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    try:
        parsed = json.loads(raw) if isinstance(raw, str) else dict(raw)
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        return {"schema_valid": False, "cpu_compatible": False, "validation_errors": [f"invalid JSON: {exc}"],
                "parsed_configuration": None, "cpu_arms": [], "cpu_actions": []}
    schema = exploration_schema(scenario)
    errors.extend(error.message for error in Draft202012Validator(schema).iter_errors(parsed))
    cpu_arms: list[tuple[Any, ...]] = []
    cpu_actions: list[dict[str, Any]] = []
    explorer = _explorer_for(scenario)
    width = int(scenario.get("width", 1600))
    height = int(scenario.get("height", 1000))
    info = {"width": width, "height": height}
    for index, value in enumerate(parsed.get("arms", []) if isinstance(parsed, dict) else []):
        try:
            arm = to_cpu_arm(value)
            if arm[0] == "keys" and any(key not in _supported_keys(explorer) for key in arm[1]):
                raise ValueError("contains a key not supported by the game controls")
            if arm[0] in {"click", "fire", "firekey"} and not explorer.brief["mouse"]:
                raise ValueError("uses mouse input, but the game controls do not support mouse input")
            if arm[0] in {"fire", "firekey"} and not explorer.brief["fire"]:
                raise ValueError("uses firing, but the game controls do not describe firing")
            if arm[0] == "firekey" and arm[1][2] not in _supported_keys(explorer):
                raise ValueError("contains a fire key not supported by the game controls")
            action = explorer._action(info, arm)
            cpu_arms.append(arm)
            cpu_actions.append(action)
        except (IndexError, TypeError, ValueError, KeyError) as exc:
            errors.append(f"arm {index}: {exc}")
    schema_valid = not list(Draft202012Validator(schema).iter_errors(parsed))
    return {"schema_valid": schema_valid, "cpu_compatible": not errors,
            "validation_errors": errors, "parsed_configuration": parsed,
            "cpu_arms": cpu_arms, "cpu_actions": cpu_actions}


def build_strategic_prompt(scenario: Mapping[str, Any]) -> str:
    configuration = scenario["cpu_configuration"]
    evidence = {
        "window_start_s": scenario["window_start_s"],
        "window_end_s": scenario["window_end_s"],
        "attached_screenshot_order": [
            {"image_index": index, "elapsed_s": image["elapsed_s"],
             "relative_s": image["relative_s"], "sampling_offset_s": image.get("sampling_offset_s", 0)}
            for index, image in enumerate(scenario.get("screenshots", []), 1)
        ],
        "executed_actions": scenario["executed_actions"],
        "score_progression": scenario.get("score_progression", []),
        "arm_statistics": scenario.get("arm_statistics", []),
    }
    return STRATEGIC_PROMPT_TEMPLATE.format(
        game_rules=scenario["game_rules"], controls=scenario["controls"],
        cpu_configuration=json.dumps(configuration, ensure_ascii=False, indent=2),
    ) + "\n\nGameplay evidence (timestamps are seconds from the episode start):\n" + json.dumps(
        evidence, ensure_ascii=False, indent=2)


def load_strategic_dataset(root: str | Path) -> list[dict[str, Any]]:
    root = Path(root)
    manifest = json.loads((root / "scenarios.json").read_text(encoding="utf-8"))
    scenarios = manifest.get("scenarios")
    if manifest.get("dataset_id") != "gcastarter-strategic-cpu-8-v1" or not isinstance(scenarios, list):
        raise ValueError(f"Invalid strategic CPU dataset: {root}")
    if len(scenarios) != 8:
        raise ValueError("Strategic CPU dataset must contain exactly eight scenarios")
    ids = set()
    counts: dict[str, int] = {}
    for scenario in scenarios:
        if scenario["id"] in ids:
            raise ValueError("Strategic scenario IDs must be unique")
        ids.add(scenario["id"])
        counts[scenario["game_id"]] = counts.get(scenario["game_id"], 0) + 1
        if len(scenario.get("screenshots", [])) != 15:
            raise ValueError(f"{scenario['id']} must contain 15 screenshots at two-second intervals")
        for image in scenario["screenshots"]:
            image_path = root / image["path"]
            if not image_path.is_file():
                raise ValueError(f"Missing strategic screenshot: {image['path']}")
            expected_hash = image.get("sha256")
            if expected_hash and hashlib.sha256(image_path.read_bytes()).hexdigest() != expected_hash:
                raise ValueError(f"Strategic screenshot checksum mismatch: {image['path']}")
        if [item.get("relative_s") for item in scenario["screenshots"]] != list(range(0, 30, 2)):
            raise ValueError(f"{scenario['id']} screenshot samples are not spaced every two seconds")
        if scenario["window_end_s"] - scenario["window_start_s"] != 30:
            raise ValueError(f"{scenario['id']} does not cover a 30-second window")
    if len(counts) != 4 or any(value != 2 for value in counts.values()):
        raise ValueError("Strategic CPU dataset must contain two scenarios per game across four games")
    return scenarios


def build_judge_prompt(scenario: Mapping[str, Any], validation: Mapping[str, Any]) -> str:
    return (
        "Assess this strategic CPU exploration recommendation using the supplied game rules, controls, "
        "screenshots sampled every two seconds, executed actions, arm-selection statistics, score progression, "
        "and deterministic validation results. Return the required JSON assessment. Use 0 for incorrect or "
        "unusable, 1 for valid but unlikely to help, 2 for relevant and potentially useful, and 3 for concrete, "
        "evidence-supported and likely useful. Judge rule consistency, relevance, potential score improvement, "
        "and evidence support separately.\n\n"
        f"Game: {scenario['game_name']}\nRules: {scenario['game_rules']}\nControls: {scenario['controls']}\n"
        f"Attached screenshots in order: {json.dumps([{'image_index': i, 'elapsed_s': image['elapsed_s']} for i, image in enumerate(scenario.get('screenshots', []), 1)], ensure_ascii=False)}\n"
        f"Actions: {json.dumps(scenario['executed_actions'], ensure_ascii=False)}\n"
        f"Score progression: {json.dumps(scenario.get('score_progression', []), ensure_ascii=False)}\n"
        f"Arm statistics: {json.dumps(scenario.get('arm_statistics', []), ensure_ascii=False)}\n"
        f"Validated proposal: {json.dumps(validation.get('parsed_configuration'), ensure_ascii=False)}\n"
        f"Validation: {json.dumps({k: validation.get(k) for k in ('schema_valid','cpu_compatible','validation_errors')}, ensure_ascii=False)}"
    )


def copy_debug_request(out: Path, scenario: Mapping[str, Any], prompt: str,
                       dataset_root: str | Path) -> dict[str, Any]:
    root = Path(dataset_root)
    asset_dir = out / "debug" / "screenshots" / scenario["id"]
    asset_dir.mkdir(parents=True, exist_ok=True)
    assets = []
    for index, image in enumerate(scenario["screenshots"]):
        source = root / image["path"]
        dest = asset_dir / f"{index:02d}_{source.name}"
        shutil.copy2(source, dest)
        assets.append({"elapsed_s": image["elapsed_s"], "path": str(dest.relative_to(out))})
    return {"system_prompt": STRATEGIC_SYSTEM_PROMPT, "user_prompt": prompt, "screenshots": assets}

