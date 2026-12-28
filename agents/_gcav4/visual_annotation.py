"""Lightweight mark-based screenshot annotation for V8 object grounding."""
from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont


def annotate_candidates(image: Image.Image, candidates) -> Image.Image:
    """Return an image with MOKA-style numbered marks over candidate boxes."""
    annotated = image.convert("RGB").copy()
    draw = ImageDraw.Draw(annotated)
    font = ImageFont.load_default()
    width, height = annotated.size
    for index, candidate in enumerate(candidates, start=1):
        box = candidate.get("bbox")
        if not isinstance(box, (list, tuple)) or len(box) != 4:
            continue
        x, y, box_width, box_height = (float(value) for value in box)
        x1 = max(0, min(width - 1, round(x)))
        y1 = max(0, min(height - 1, round(y)))
        x2 = max(0, min(width - 1, round(x + max(1, box_width))))
        y2 = max(0, min(height - 1, round(y + max(1, box_height))))
        label = str(candidate.get("candidate_id") or f"c{index}").upper()
        colour = (35, 225, 255)
        draw.rectangle((x1, y1, x2, y2), outline=colour, width=max(2, width // 480))
        left, top, right, bottom = draw.textbbox((0, 0), label, font=font)
        text_width, text_height = right - left, bottom - top
        label_x = max(0, min(width - text_width - 2, x1))
        label_y = max(0, min(height - text_height - 2, y1 - text_height - 3))
        draw.rectangle((label_x, label_y, label_x + text_width + 2,
            label_y + text_height + 2), fill=(15, 30, 40))
        draw.text((label_x + 1, label_y + 1), label, fill=colour, font=font)
    return annotated
