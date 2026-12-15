"""Compose official-format Lumine 2 prompts from public game metadata."""

from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Any


LUMINE_PROMPT_ROOT = Path(__file__).with_name("prompts") / "lumine2"
BASE_PROMPT_PATH = LUMINE_PROMPT_ROOT / "base_en.txt"
MODE_PROMPT_ROOT = LUMINE_PROMPT_ROOT / "modes"

GENERIC_VISUAL_OBJECTIVE = (
    "Infer the game's objective from the visible screen and any public instructions. "
    "Identify supported controls and make steady progress toward the apparent goal."
)
GENERIC_VISUAL_DESCRIPTION = (
    "No public game description is available. Infer the mechanics and objective from "
    "the visible title, instructions, and gameplay."
)
GENERIC_VISUAL_CONTROLS = (
    "No public control instructions are available. Read controls from visible game "
    "instructions and use controls supported by the runtime."
)

_METADATA_FIELDS = ("title", "genre", "description", "controls")
_MAX_METADATA_CHARS = 8_000
_MAX_ID_CHARS = 256


def _metadata_text(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    value = value.strip()
    if len(value) > _MAX_METADATA_CHARS:
        value = value[:_MAX_METADATA_CHARS].rstrip() + " [public metadata truncated]"
    return value


def compose_lumine_prompt(*, game_id: str, reasoning: bool,
                          public_info: Mapping[str, Any] | None = None,
                          instruction: str | None = None,
                          history_rounds: int | None = None
                          ) -> tuple[str, dict[str, Any]]:
    """Build the stable episode prompt and bounded composition evidence."""
    if not isinstance(game_id, str) or not game_id.strip():
        raise ValueError("Lumine prompt requires a non-empty public game ID")
    game_id = " ".join(game_id.strip().split())
    if len(game_id) > _MAX_ID_CHARS:
        raise ValueError("Lumine public game ID exceeds the supported length")

    metadata = public_info if isinstance(public_info, Mapping) else {}
    fields = {name: _metadata_text(metadata.get(name)) for name in _METADATA_FIELDS}
    fields_present = [name for name in _METADATA_FIELDS if fields[name]]
    title = " ".join(fields["title"].split()) or game_id
    genre = " ".join(fields["genre"].split())
    description = fields["description"] or GENERIC_VISUAL_DESCRIPTION
    controls = fields["controls"] or GENERIC_VISUAL_CONTROLS
    explicit_instruction = _metadata_text(instruction)
    if explicit_instruction:
        objective = explicit_instruction
        objective_source = "explicit_override"
    elif fields["description"]:
        objective = fields["description"]
        objective_source = "public_description"
    else:
        objective = GENERIC_VISUAL_OBJECTIVE
        objective_source = "visual_fallback"

    if not BASE_PROMPT_PATH.is_file():
        raise ValueError(f"Missing shared Lumine prompt body: {BASE_PROMPT_PATH}")
    mode = "reasoning" if reasoning else "instant"
    mode_path = MODE_PROMPT_ROOT / f"{mode}.en.txt"
    if not mode_path.is_file():
        raise ValueError(f"Missing official Lumine mode prompt: {mode_path}")

    base = BASE_PROMPT_PATH.read_text(encoding="utf-8-sig").strip()
    if not base:
        raise ValueError(f"Empty shared Lumine prompt body: {BASE_PROMPT_PATH}")
    mode_template = mode_path.read_text(encoding="utf-8-sig").strip()
    if "<instruction>" not in mode_template:
        raise ValueError(f"Lumine mode template is missing <instruction>: {mode_path}")
    if "<history_rounds>" in mode_template:
        if history_rounds is None:
            raise ValueError("Reasoning prompt requires the server's reasoning_history_rounds")
        mode_template = mode_template.replace("<history_rounds>", str(history_rounds))
    mode_template = mode_template.replace("<instruction>", objective)

    game_section = ["**Current game**", title]
    if genre:
        game_section.extend(["", "**Genre**", genre])
    game_section.extend(["", "**Basic controls for the current game**", controls])
    if description and description != objective:
        game_section.extend(["", "**Game mechanics and gameplay instructions**", description])
    if re.search(r"\bclick\s+(?:the\s+)?(?:play|start)\b", controls, re.IGNORECASE):
        game_section.extend([
            "",
            "**Starting from the title screen**",
            "When the screen shows a visible Play or Start button, move the pointer to the center "
            "of that button's visible rectangle, then press LB briefly to activate it. Do not "
            "guess a screen coordinate or click near the button. The pointer starts at the center "
            "of the viewport when no prior pointer position is reported; track each relative dx/dy "
            "movement from that position. Check the next image to confirm the screen changed. If "
            "it did not, correct the pointer alignment before trying another click; do not repeat "
            "clicks at the same position.",
        ])
    game_section.extend([
        "",
        "**Mouse and click action mapping**",
        "Mouse dx/dy values are relative movement from the current pointer position, not absolute coordinates. "
        "Measure dx/dy in pixels of the image you see; if that image is resized, GCA scales the movement "
        "proportionally to the native viewport. Do not calculate movement in native viewport pixels. "
        "At episode start, if no pointer position is reported, the pointer begins at the center of the viewport; "
        "track your own relative movements from there when the pointer is not visible. "
        "For a visible button, move the pointer toward the visible target using relative dx/dy, then include "
        "LB in the action slice that performs the click. A mouse move alone does not click. A click is a short "
        "LB press in one slice. The left mouse button maps to LB; the right mouse button maps to RB; the "
        "middle mouse button maps to MB. To keep the left button held, include LB in each consecutive slice "
        "where it must stay held; an empty slice releases it. Repeat the same rule with RB or MB when needed.",
        "",
        "Use these public game details to understand the game. They do not change "
        "the required action format or valid key names.",
    ])
    prompt = "\n\n".join((base, "\n".join(game_section), mode_template))
    evidence = {
        "game_id": game_id,
        "state": "completed",
        "mode": mode,
        "metadata_fields_present": fields_present,
        "objective_source": objective_source,
        "used_visual_fallback": objective_source == "visual_fallback",
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "prompt_chars": len(prompt),
    }
    return prompt, evidence


def build_lumine_prompt(*, game_id: str, reasoning: bool,
                        public_info: Mapping[str, Any] | None = None,
                        instruction: str | None = None,
                        history_rounds: int | None = None) -> str:
    """Build one official-format game and mode prompt from episode metadata."""
    prompt, _ = compose_lumine_prompt(
        game_id=game_id, reasoning=reasoning, public_info=public_info,
        instruction=instruction, history_rounds=history_rounds)
    return prompt


__all__ = [
    "BASE_PROMPT_PATH",
    "GENERIC_VISUAL_OBJECTIVE",
    "LUMINE_PROMPT_ROOT",
    "MODE_PROMPT_ROOT",
    "build_lumine_prompt",
    "compose_lumine_prompt",
]
