from __future__ import annotations

import base64
import json
from copy import deepcopy
from pathlib import Path
from typing import Any


CONFIG_DIR = Path(__file__).resolve().parent / "configs"


def load_variant(name: str, config_dir: str | Path = CONFIG_DIR) -> dict[str, Any]:
    path = Path(config_dir) / f"{name.upper()}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["name"] = name.upper()
    data["schema"] = json.loads((Path(config_dir) / data["schema_file"]).read_text(encoding="utf-8"))
    return data


def _image_item(path: Path) -> dict[str, Any]:
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}}


def build_messages(scenario: dict[str, Any], variant: dict[str, Any], dataset_root: str | Path) -> list[dict[str, Any]]:
    template = str(variant["prompt_template"])
    system = template
    for key in ("game_name", "game_rules", "controls"):
        system = system.replace("{" + key + "}", str(scenario[key]))
    root = Path(dataset_root)
    history = scenario.get("history", [])[-5:]
    content: list[dict[str, Any]] = [{"type": "text", "text": "Previous screenshot/action pairs:"}]
    for index, pair in enumerate(history, start=1):
        content.append({"type": "text", "text":
            f"Previous observation {index} at {pair.get('elapsed_s', 0):.1f}s; "
            f"executed action: {json.dumps(pair['action'], ensure_ascii=False, separators=(',', ':'))}"
        })
        content.append(_image_item(root / pair["screenshot"]))
    content.append({"type": "text", "text": "current game screen"})
    content.append(_image_item(root / scenario["screenshot"]))
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": content},
    ]


def schema_for_scenario(variant: dict[str, Any], scenario: dict[str, Any]) -> dict[str, Any]:
    schema = deepcopy(variant["schema"])
    keys = list(scenario["allowed_keys"])
    if variant["name"] == "A":
        schema["properties"]["keys"]["items"]["enum"] = keys
        if not scenario["mouse_enabled"]:
            schema["properties"]["mouse_dx"] = {"const": 0}
            schema["properties"]["mouse_dy"] = {"const": 0}
            schema["properties"]["mouse_buttons"] = {"type": "array", "maxItems": 0}
            schema["properties"]["scroll"] = {"const": 0}
    else:
        schema["properties"]["steps"]["items"]["properties"]["keys"]["items"]["enum"] = keys
        if not scenario["mouse_enabled"]:
            schema["properties"]["mouse_dx"] = {"const": 0}
            schema["properties"]["mouse_dy"] = {"const": 0}
            schema["properties"]["scroll"] = {"const": 0}
            schema["properties"]["steps"]["items"]["properties"]["mouse_buttons"] = {
                "type": "array", "maxItems": 0,
            }
    return schema

