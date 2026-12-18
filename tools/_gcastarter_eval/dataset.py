from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def load_dataset(root: str | Path) -> list[dict[str, Any]]:
    root = Path(root)
    manifest = json.loads((root / "scenarios.json").read_text(encoding="utf-8"))
    if manifest.get("schema_version") not in {1, 2} or not isinstance(manifest.get("scenarios"), list):
        raise ValueError(f"Invalid GCA Starter evaluation dataset: {root}")
    scenarios = manifest["scenarios"]
    ids = [str(item.get("id", "")) for item in scenarios]
    if len(ids) != len(set(ids)):
        raise ValueError("Dataset scenario IDs must be unique")
    for scenario in scenarios:
        if manifest.get("schema_version") >= 2:
            if "expected_visible_score" not in scenario or "expected_score_label" not in scenario:
                raise ValueError(f"Scenario {scenario.get('id')} lacks expected score annotations")
            score = scenario["expected_visible_score"]
            label = scenario["expected_score_label"]
            if score is not None and (isinstance(score, bool) or not isinstance(score, (int, float))):
                raise ValueError(f"Scenario {scenario.get('id')} has an invalid expected visible score")
            if label is not None and (not isinstance(label, str) or not label.strip()):
                raise ValueError(f"Scenario {scenario.get('id')} has an invalid expected score label")
            if (score is None) != (label is None):
                raise ValueError(f"Scenario {scenario.get('id')} score and score label availability disagree")
        for ref in [scenario["screenshot"], *(pair["screenshot"] for pair in scenario.get("history", []))]:
            path = root / ref
            if not path.is_file():
                raise ValueError(f"Scenario {scenario['id']} references missing image: {ref}")
            expected = scenario.get("image_sha256", {}).get(ref)
            if expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                raise ValueError(f"Screenshot checksum mismatch for {scenario['id']}: {ref}")
    return scenarios


def select_scenarios(
    scenarios: list[dict[str, Any]], *, games: list[str] | None = None,
    scenario_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    selected = scenarios
    if games:
        game_ids = {game.casefold() for game in games}
        selected = [item for item in selected if str(item["game_id"]).casefold() in game_ids]
    if scenario_ids:
        wanted = {scenario_id.casefold() for scenario_id in scenario_ids}
        selected = [item for item in selected if str(item["id"]).casefold() in wanted]
    return selected

