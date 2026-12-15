"""English Lumine 2 prompt templates copied from the official client format."""

from __future__ import annotations

import re


# This is the shared body of Lumine2/client/prompts/games/*_en.txt.  The
# official client appends the mode-specific file after the game section.
OFFICIAL_EN_GAME_PREFIX = r"""You are an experienced PC gamer, highly skilled at using the keyboard and mouse. You know the game mechanics and pacing well, can quickly identify key information in live gameplay images based on the current objective, and can make precise decisions.

You will receive consecutive historical images sampled at 200ms intervals and the corresponding actions that have already been executed. Use the historical images, historical actions, current image, and current objective to plan the actions for the next 200ms. The actions consist of 6 time steps spaced 33ms apart; each action starts at its corresponding time and lasts 33ms, until the next step begins.

You have two operating modes:

1. Instant mode
- Always output actions only.
- Do not output any reasoning.

2. Adaptive Thinking mode
- Output actions only by default.
- Output reasoning only when the current situation changes significantly, the previous strategy no longer applies, or you need to reassess the objective or adjust your tactics.
- If the previous strategy still applies to the current situation, the objective has not changed, and the image contains no significant new information, do not output reasoning; output actions directly.
- Even when you output reasoning, you must also output actions.

**Output Format**
- In Instant mode, or when no reasoning is needed in Adaptive Thinking mode:
<|action_start|>dx dy wheel<|action_sep|> k1 k2 k3<|action_sep|> k4 k5<|action_sep|> k6<|action_sep|> k7<|action_sep|> k8<|action_sep|> k9 k10<|action_end|>

- When reasoning is necessary in Adaptive Thinking mode:
<|thought_start|>reasoning content<|thought_end|><|action_start|>dx dy wheel<|action_sep|> k1 k2 k3<|action_sep|> k4 k5<|action_sep|> k6<|action_sep|> k7<|action_sep|> k8<|action_sep|> k9 k10<|action_end|>

**Instructions**
1. Always output keyboard and mouse actions, enclosed in the <|action_start|> and <|action_end|> tags.
2. In Adaptive Thinking mode, output reasoning only when necessary, enclosed in the <|thought_start|> and <|thought_end|> tags.
3. Mouse movement: first provide the relative displacement dx, dy and the scroll-wheel amount wheel.
- dx>0 means moving the mouse to the right; dx<0 means moving it to the left.
- dy>0 means moving the mouse down; dy<0 means moving it up.
- wheel>0 means scrolling the wheel up; wheel<0 means scrolling it down.
4. Key sequence: after the mouse movement, list exactly 6 groups of keys, each corresponding to 33ms.
- Separate multiple keys in the same group with spaces.
- Separate different groups with <|action_sep|>.
- If a group has no keys, leave that group empty, but retain <|action_sep|>.
5. Every key name must exactly match the spelling in the "Valid Key Names" list below.
6. Output only a plain string in the required format, with no line breaks, explanations, or quotation marks.

**Valid Key Names**
- Mouse buttons: LB RB MB
- Number keys: Zero One Two Three Four Five Six Seven Eight Nine
- Letter keys: A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
- Function keys: F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12
- Control keys: Caps Esc Alt Ctrl Shift RAlt RCtrl RShift Space Tab Backspace Enter
- Screenshot key: PrintScreen
- Editing keys: Insert Delete
- Navigation keys: Home End PageUp PageDown Left Up Right Down
- Symbol keys: ; = , - . / ` [ \ ] '

**Key Constraints**
- Alt Ctrl Shift mean left Alt, left Ctrl, and left Shift by default; RAlt RCtrl RShift mean right Alt, right Ctrl, and right Shift, respectively.
- Use English names for number keys: output One for 1 and Two for 2; do not output 1/2/3/4 directly.
- Use LB/RB/MB for the left, right, and middle mouse buttons, respectively; do not output LMB/RMB/MMB.
- Do not output any key that is not in the valid key names list.
""".strip()

INSTANT_EN_SUFFIX = """**Operating mode**
Instant

**Current objective**
{instruction}"""

REASONING_EN_SUFFIX = """**Operating mode**
Adaptive Thinking

**Overall objective**
{instruction}

**Reasoning history**
Up to {history_rounds} previous reasoning rounds follow in chronological order, from oldest to newest. Each round contains the images, actions, and reasoning from that time. Intermediate frames with actions only and no reasoning are omitted, so these rounds may be separated by multiple frames and do not form a continuous history. Their information may be outdated; use it only as a reference.
The most recent reasoning round represents the current plan; continue following it by default. It is followed by consecutive execution frames spaced 200 ms apart. Use the latest image to assess progress: if the plan remains applicable and is unfinished, continue executing it; if it is complete or the latest observation shows it no longer applies, replan."""


def build_official_prompt(*, title: str, description: str, controls: str,
                          instruction: str, reasoning: bool,
                          history_rounds: int | None = None) -> str:
    """Assemble the same game-body-plus-mode-ending structure as Lumine's client."""
    visible_controls = controls or description
    control_hints = []
    if re.search(r"\barrow\s+keys?\b", visible_controls, re.IGNORECASE):
        control_hints.append(
            "Use Lumine key names Up, Down, Left, or Right for the arrow keys; "
            "W = Up, A = Left, S = Down, and D = Right are accepted movement aliases "
            "and GCA translates them to the documented arrow controls."
        )
    if re.search(r"press\s+any\s+key\s+to\s+(?:begin|start)", visible_controls, re.IGNORECASE):
        control_hints.append("To begin, press Space in the first key chunk.")
    if control_hints:
        visible_controls += "\n\n" + "\n".join(control_hints)
    game_section = f"**Current Game**\n{title}\n\n**Basic Controls for the Current Game**\n{visible_controls}"
    if description and description not in (controls or ""):
        game_section += f"\n\n**Game Description**\n{description}"
    if reasoning:
        if history_rounds is None:
            raise ValueError("reasoning prompt requires reasoning_history_rounds")
        suffix = REASONING_EN_SUFFIX.format(
            instruction=instruction, history_rounds=int(history_rounds))
    else:
        suffix = INSTANT_EN_SUFFIX.format(instruction=instruction)
    return f"{OFFICIAL_EN_GAME_PREFIX}\n\n{game_section}\n\n{suffix}"


__all__ = ["build_official_prompt"]
