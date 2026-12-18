from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

from .score_evaluation import SCORE_SCHEMA


CONFIG_DIR = Path(__file__).resolve().parent / "configs"


def load_score_variant(name: str) -> dict[str, Any]:
    path = CONFIG_DIR / f"agent57_{name.upper()}.json"
    variant = json.loads(path.read_text(encoding="utf-8"))
    variant["name"] = name.upper()
    variant["schema"] = json.loads((CONFIG_DIR / variant["schema_file"]).read_text(encoding="utf-8"))
    return variant


def build_score_messages(scenario: dict[str, Any], variant: dict[str, Any], dataset_root: str | Path) -> list[dict[str, Any]]:
    system = str(variant["system_prompt"])
    user = str(variant["user_prompt_template"])
    for key in ("game_name", "game_rules"):
        system = system.replace("{" + key + "}", str(scenario[key]))
        user = user.replace("{" + key + "}", str(scenario[key]))
    image = Path(dataset_root) / scenario["screenshot"]
    encoded = base64.b64encode(image.read_bytes()).decode("ascii")
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": [
            {"type": "text", "text": user},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{encoded}"}},
        ]},
    ]


def score_schema(variant: dict[str, Any]) -> dict[str, Any]:
    return variant.get("schema", SCORE_SCHEMA)
