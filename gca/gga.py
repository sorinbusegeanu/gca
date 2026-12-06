"""Public GGA practice-suite metadata and scoring helpers."""

from __future__ import annotations

import json
import math
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PRACTICE_ROOT = ROOT / "games" / "benchmark" / "gga-practice"
GAMES_JSON = PRACTICE_ROOT / "games.json"
OFFICIAL_GAME_ORDER = (
    "asteroid_capitalist",
    "blarglike",
    "cavebots",
    "off_line",
)


def load_ds01_games() -> dict[str, GGAGame]:
    """Load the ten validated DS-01 game definitions for official-runtime runs."""
    import yaml

    manifest = json.loads((ROOT / "datasets" / "browser_games_v1" / "manifest.json").read_text())
    games: dict[str, GGAGame] = {}
    for row in manifest.get("games", []):
        if row.get("status") != "validated":
            continue
        game_id = str(row["candidate_id"])
        task_id = str(row.get("validation", {}).get("task_id", ""))
        task_path = ROOT / "catalog" / "tasks" / game_id / f"{task_id}.yaml"
        task = yaml.safe_load(task_path.read_text(encoding="utf-8"))
        raw = yaml.safe_load((ROOT / "catalog" / "games" / f"{game_id}.yaml").read_text(encoding="utf-8"))
        target = float(task["task_target_score_field"])
        floor = float(task.get("task_start_score_field") or 0)
        games[game_id] = GGAGame(
            game_id=game_id, title=str(row.get("title") or game_id),
            genre=str(row.get("genre") or ""), description=str(raw.get("game_rules") or ""),
            controls=str(raw.get("game_roles", [{}])[0].get("context", {}).get("control_notes", "")),
            directory=ROOT / "games" / "benchmark" / game_id,
            width=int(raw.get("width", 1280)), height=int(raw.get("height", 720)),
            metric="score", direction="maximize", reference=target, floor=floor)
    return games
GGA_FPS = 20
GGA_GRID_FRAMES = 4
GGA_DECISION_INTERVAL_S = GGA_GRID_FRAMES / GGA_FPS
GGA_DEFAULT_DURATION_S = 10 * 60
GGA_DECISION_LIMIT_S = 90


@dataclass(frozen=True, slots=True)
class GGAGame:
    game_id: str
    title: str
    genre: str
    description: str
    controls: str
    directory: Path
    width: int
    height: int
    metric: str
    direction: str
    reference: float
    floor: float


def load_practice_games(path: Path = GAMES_JSON) -> dict[str, GGAGame]:
    """Load the bundled official practice metadata without trusting data to the agent."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    default_width, default_height = raw["default_viewport"]
    games: dict[str, GGAGame] = {}
    for game_id, row in raw["games"].items():
        score = row.get("scoring") or {}
        viewport = row.get("viewport", [default_width, default_height])
        reference = score.get("reference")
        direction = score.get("direction")
        if not isinstance(reference, (int, float)) or reference <= 0:
            raise ValueError(f"{game_id}: missing positive scoring.reference")
        if direction not in {"maximize", "minimize"}:
            raise ValueError(f"{game_id}: unsupported scoring.direction {direction!r}")
        entry = Path(str(row["entry"]))
        # The vendored game bundle uses the game slug as its directory. Its original
        # competition entry path is retained in games.json for provenance only.
        game_dir = path.parent / game_id
        if not (game_dir / "index.html").is_file():
            raise FileNotFoundError(f"{game_id}: missing bundled index.html in {game_dir}")
        games[game_id] = GGAGame(
            game_id=game_id,
            title=str(row["title"]),
            genre=str(row.get("genre", "")),
            description=str(row.get("description", "")),
            controls=str(row.get("controls", "")),
            directory=game_dir,
            width=int(viewport[0]),
            height=int(viewport[1]),
            metric=str(score.get("metric", "score")),
            direction=direction,
            reference=float(reference),
            floor=max((float(value) for value in (score.get("floor"), score.get("idle")) if value is not None), default=0.0),
        )
    missing = set(OFFICIAL_GAME_ORDER) - games.keys()
    if missing:
        raise ValueError(f"GGA practice metadata missing: {', '.join(sorted(missing))}")
    return games


def normalize_gga_score(
    value: float, reference: float, direction: str = "maximize", floor: float = 0.0
) -> float:
    """Match the organizer's gga.scoring.normalize implementation (returns [0, 1])."""
    if not all(math.isfinite(v) for v in (value, reference, floor)):
        raise ValueError("non-finite score inputs are not valid")
    if direction == "minimize":
        fraction = reference / value if value > 0 else 0.0
    elif direction == "maximize":
        if reference <= floor:
            raise ValueError("reference must exceed floor")
        fraction = (value - floor) / (reference - floor)
    else:
        raise ValueError(f"unsupported scoring direction: {direction!r}")
    return min(1.0, max(0.0, fraction))


def aggregate_gga_scores(scores: dict[str, float | None]) -> float | None:
    """Official unweighted mean; unavailable/unplayed results score zero."""
    if not scores:
        return None
    values = [0.0 if value is None else float(value) for value in scores.values()]
    if not all(math.isfinite(value) for value in values):
        raise ValueError("aggregate scores must be finite")
    return sum(values) / len(values)


def game_seed(seed: int, game_id: str) -> int:
    """Stable per-game seed (not Python's process-randomized hash)."""
    return zlib.crc32(f"{seed}:{game_id}".encode("utf-8")) & 0xFFFFFFFF


def next_decision_boundary(elapsed_s: float) -> float:
    """Return the next 200 ms GGA decision boundary, never the current boundary."""
    frame = math.floor(max(0.0, elapsed_s) * GGA_FPS + 1e-9)
    grid = frame // GGA_GRID_FRAMES + 1
    return grid * GGA_DECISION_INTERVAL_S


__all__ = [
    "GGA_DECISION_INTERVAL_S",
    "GGA_DECISION_LIMIT_S",
    "GGA_DEFAULT_DURATION_S",
    "GGAGame",
    "OFFICIAL_GAME_ORDER",
    "aggregate_gga_scores",
    "game_seed",
    "load_practice_games",
    "next_decision_boundary",
    "normalize_gga_score",
]
