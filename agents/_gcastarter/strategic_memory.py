"""Persistent, non-executable strategic knowledge shared across games."""

from __future__ import annotations

import os
from pathlib import Path
import tempfile
import re


DEFAULT_MEMORY_PATH = Path(__file__).with_name("memory.md")
MAX_MEMORY_WORDS = 1200


def _bounded_markdown_memory(content: str, max_words: int) -> str:
    """Keep complete Markdown lessons within budget rather than slicing a lesson."""
    if max_words <= 0:
        return ""
    lines = str(content or "").splitlines()
    blocks: list[tuple[str, bool]] = []
    current: list[str] = []
    for line in lines:
        if not line.strip():
            if current:
                blocks.append(("\n".join(current), bool(re.match(r"^\s*#{1,6}\s", current[0]))))
                current = []
            continue
        is_heading = bool(re.match(r"^\s*#{1,6}\s", line))
        is_bullet = bool(re.match(r"^\s*(?:[-*+] |\d+\. )", line))
        if current and (is_heading or is_bullet):
            blocks.append(("\n".join(current), bool(re.match(r"^\s*#{1,6}\s", current[0]))))
            current = []
        current.append(line.rstrip())
    if current:
        blocks.append(("\n".join(current), bool(re.match(r"^\s*#{1,6}\s", current[0]))))

    output: list[str] = []
    pending_heading: str | None = None
    used = 0
    for block, is_heading in blocks:
        count = len(block.split())
        if is_heading:
            pending_heading = block
            continue
        heading_cost = len(pending_heading.split()) if pending_heading else 0
        if used + heading_cost + count <= max_words:
            if pending_heading:
                output.append(pending_heading)
                used += heading_cost
                pending_heading = None
            output.append(block)
            used += count
    if not output and pending_heading and len(pending_heading.split()) <= max_words:
        output.append(pending_heading)
    return "\n\n".join(output)


def load_memory(path: Path = DEFAULT_MEMORY_PATH, *,
                max_words: int = MAX_MEMORY_WORDS) -> str:
    """Read transferable advice, bounded without truncating individual lessons."""
    if max_words < 0:
        raise ValueError("memory word limit must be non-negative")
    try:
        content = Path(path).read_text(encoding="utf-8").strip()
        return _bounded_markdown_memory(content, max_words)
    except FileNotFoundError:
        return ""


def consolidate_memory(path: Path, content: str, *, max_words: int = MAX_MEMORY_WORDS) -> str:
    """Deduplicate exact advice lines and atomically persist the reviewed memory."""
    if max_words < 0:
        raise ValueError("memory word limit must be non-negative")
    lines = []
    seen = set()
    for raw_line in str(content or "").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        key = " ".join(line.lstrip("- *#").split()).casefold()
        if key and key not in seen:
            seen.add(key)
            lines.append(line)
    normalized = _bounded_markdown_memory("\n".join(lines), max_words)
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix=f".{target.name}.", dir=target.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(normalized + ("\n" if normalized else ""))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary_name, target)
    except BaseException:
        try:
            os.unlink(temporary_name)
        except FileNotFoundError:
            pass
        raise
    return normalized
