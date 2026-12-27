"""Image preparation for V4 asynchronous strategic model requests."""

from __future__ import annotations

import hashlib
import math
from pathlib import Path

from PIL import Image


MAX_STRATEGIC_IMAGE_PIXELS = 800_000
TARGET_STRATEGIC_IMAGE_PIXELS = 750_000


def prepare_strategic_screenshot(image_path: str | Path,
                                 output_directory: str | Path) -> Path:
    """Return an LLM-only image path resized when the source exceeds the pixel cap.

    The original file is never modified. Images at or below the cap are returned
    unchanged; larger images are proportionally scaled to approximately 750,000
    pixels and cached in the supplied temporary output directory.
    """
    source = Path(image_path)
    with Image.open(source) as image:
        width, height = image.size
        pixels = width * height
        if pixels <= MAX_STRATEGIC_IMAGE_PIXELS:
            return source

        scale = math.sqrt(TARGET_STRATEGIC_IMAGE_PIXELS / pixels)
        target_size = (max(1, int(width * scale)), max(1, int(height * scale)))
        resized = image.resize(target_size, Image.Resampling.LANCZOS)
        source_stat = source.stat()
        cache_value = (f"{source.resolve()}:{source_stat.st_size}:{source_stat.st_mtime_ns}:"
                       f"{target_size[0]}x{target_size[1]}")
        cache_key = hashlib.sha256(cache_value.encode("utf-8")).hexdigest()[:20]
        image_format = image.format or "JPEG"
        extension = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}.get(
            image_format.upper(), ".img")
        output_directory = Path(output_directory)
        output_directory.mkdir(parents=True, exist_ok=True)
        target = output_directory / f"strategic-{cache_key}{extension}"
        if target.exists():
            return target

        if image_format.upper() == "JPEG" and resized.mode not in {"RGB", "L"}:
            resized = resized.convert("RGB")
        save_options = {"format": image_format}
        if image_format.upper() == "JPEG":
            save_options.update(quality=95, optimize=True)
        resized.save(target, **save_options)
        return target
