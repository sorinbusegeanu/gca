"""Load official-format, game-specific Lumine 2 English prompt assets."""

from __future__ import annotations

from pathlib import Path
import re


LUMINE_PROMPT_ROOT = Path(__file__).with_name("prompts") / "lumine2"
GAME_PROMPT_ROOT = LUMINE_PROMPT_ROOT / "games"
MODE_PROMPT_ROOT = LUMINE_PROMPT_ROOT / "modes"

GAME_OBJECTIVES = {
    "asteroid_capitalist": (
        "Click Play to start or restart the run, destroy rival ships while staying alive, "
        "and maximize dollars earned from kills."
    ),
    "blarglike": (
        "Press any key to begin the dungeon, gather nutrients and batteries, descend the stairs "
        "before the battery runs out, and maximize floor multiplied by nutrients gathered."
    ),
    "cavebots": (
        "Click PLAY to start a battle, dig out from the Core, build defenses against the mutant "
        "attacks, protect the Core, and maximize its survival time. Destroy the mutant base if feasible."
    ),
    "off_line": (
        "Press Space to start or restart the run, stay on the green line, collect blue healing "
        "squares, avoid orange squares, and maximize time spent on the line."
    ),
}


def build_lumine_prompt(*, game_id: str, reasoning: bool,
                        instruction: str | None = None,
                        history_rounds: int | None = None) -> str:
    """Join a static game prompt and the official English mode template."""
    if not isinstance(game_id, str) or re.fullmatch(r"[a-z0-9_]+", game_id) is None:
        raise ValueError(f"Invalid Lumine game ID: {game_id!r}")
    game_path = GAME_PROMPT_ROOT / f"{game_id}_en.txt"
    if not game_path.is_file():
        raise ValueError(f"No English Lumine prompt for game {game_id!r}: {game_path}")

    mode = "reasoning" if reasoning else "instant"
    mode_path = MODE_PROMPT_ROOT / f"{mode}.en.txt"
    if not mode_path.is_file():
        raise ValueError(f"Missing official Lumine mode prompt: {mode_path}")

    game_body = game_path.read_text(encoding="utf-8-sig").rstrip()
    if not game_body:
        raise ValueError(f"Empty Lumine game prompt: {game_path}")
    mode_template = mode_path.read_text(encoding="utf-8-sig").strip()
    objective = instruction if instruction is not None else GAME_OBJECTIVES.get(game_id)
    if not objective:
        raise ValueError(f"No game-specific Lumine objective for game {game_id!r}")
    if "<instruction>" not in mode_template:
        raise ValueError(f"Lumine mode template is missing <instruction>: {mode_path}")
    if "<history_rounds>" in mode_template:
        if history_rounds is None:
            raise ValueError(
                "Reasoning prompt requires the server's reasoning_history_rounds"
            )
        mode_template = mode_template.replace("<history_rounds>", str(history_rounds))
    return (game_body + "\n\n" + mode_template).replace("<instruction>", objective)


__all__ = [
    "GAME_OBJECTIVES",
    "GAME_PROMPT_ROOT",
    "LUMINE_PROMPT_ROOT",
    "build_lumine_prompt",
]
