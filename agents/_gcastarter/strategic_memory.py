"""Persistent, non-executable strategic knowledge shared across games."""

from __future__ import annotations

import os
from pathlib import Path
import tempfile


DEFAULT_MEMORY_PATH = Path(__file__).with_name("memory.md")
MAX_MEMORY_WORDS = 1200


def load_memory(path: Path = DEFAULT_MEMORY_PATH) -> str:
    """Read transferable advice, treating a missing file as an empty memory."""
    try:
        return Path(path).read_text(encoding="utf-8").strip()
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
    normalized = "\n".join(lines)
    words = normalized.split()
    if len(words) > max_words:
        normalized = " ".join(words[:max_words])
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
