"""Persistent, non-executable strategic knowledge shared across games."""

from __future__ import annotations

import os
from pathlib import Path
import tempfile
import re
from collections.abc import Iterable, Sequence

from filelock import FileLock


DEFAULT_MEMORY_PATH = Path(__file__).with_name("memory.md")
MAX_MEMORY_WORDS = 1200

STRATEGIC_PRINCIPLES = (
    "Identify the scoring objective from game instructions and observed score changes before optimizing movement or activity.",
    "Treat action acceptance and visual change as execution evidence, not proof of score improvement; compare outcomes against the scoring objective.",
    "Prefer short, controlled experiments that change one behaviour at a time; retain strategies only after repeated outcomes or a clear causal link.",
    "Reassess threats, opportunities and the immediate objective after major state changes; discard position-specific assumptions when the scene changes.",
)

_SEMANTIC_ALIASES = {
    "scoring": "score", "scored": "score", "scores": "score",
    "goals": "objective", "goal": "objective", "objectives": "objective",
    "instructions": "rule", "rules": "rule", "gameplay": "game",
    "movement": "action", "moves": "action", "moving": "action",
    "activities": "action", "activity": "action", "behaviour": "action",
    "behaviours": "action", "behavior": "action", "behaviors": "action",
    "accepted": "accept", "acceptance": "accept", "visual": "screen",
    "pixels": "screen", "changes": "change", "changed": "change",
    "improvement": "improve", "improved": "improve", "improving": "improve",
    "outcomes": "outcome", "results": "outcome", "result": "outcome",
    "proof": "evidence", "proves": "evidence", "causal": "cause",
    "causation": "cause", "experiments": "experiment", "experimental": "experiment",
    "brief": "short", "briefly": "short", "routes": "route", "path": "route",
    "paths": "route", "chasing": "pursuit", "chase": "pursuit",
    "pursuits": "pursuit", "unsafe": "risk", "dangerous": "risk",
    "threats": "threat", "hazards": "threat", "opportunities": "opportunity",
    "assumptions": "assumption", "positions": "position", "scenes": "scene",
    "reassess": "reassess", "reevaluate": "reassess", "re-evaluate": "reassess",
}
_SEMANTIC_STOP_WORDS = {
    "a", "an", "and", "as", "at", "be", "before", "by", "can", "for", "from",
    "in", "into", "is", "it", "of", "on", "only", "or", "the", "their", "then",
    "this", "to", "when", "with", "without", "that", "after", "each", "one",
}
_ACTION_TERMS = {"aim", "alternate", "attack", "collect", "dodge", "fire", "hold",
    "interact", "jump", "move", "press", "release", "reverse", "retreat", "switch",
    "target", "turn", "wait"}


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


def _semantic_tokens(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", str(text or "").casefold())
    return {_SEMANTIC_ALIASES.get(word, word) for word in words
        if word not in _SEMANTIC_STOP_WORDS and len(word) > 1}


def _knowledge_units(content: str) -> list[str]:
    units = []
    for line in str(content or "").splitlines():
        value = re.sub(r"^\s*(?:[-*+] |\d+[.)] )", "", line).strip()
        if not value or re.match(r"^#{1,6}\s", value):
            continue
        units.extend(part.strip() for part in re.split(r"(?<=[.!?;])\s+", value)
                     if part.strip())
    return units


def _knowledge_entries(content: str) -> list[str]:
    """Return complete persisted lesson lines without splitting their sentences."""
    entries = []
    for line in str(content or "").splitlines():
        value = re.sub(r"^\s*(?:[-*+] |\d+[.)] )", "", line).strip()
        if value and not re.match(r"^#{1,6}\s", value):
            entries.append(" ".join(value.split()))
    return entries


def _semantically_duplicate(candidate: str, references: Iterable[str]) -> bool:
    candidate_tokens = _semantic_tokens(candidate)
    if len(candidate_tokens) < 4:
        return False
    for reference in references:
        reference_tokens = _semantic_tokens(reference)
        if len(reference_tokens) < 4:
            continue
        overlap = len(candidate_tokens & reference_tokens)
        union = len(candidate_tokens | reference_tokens)
        jaccard = overlap / union if union else 0.0
        size_ratio = min(len(candidate_tokens), len(reference_tokens)) / max(
            len(candidate_tokens), len(reference_tokens))
        novel_tokens = candidate_tokens - reference_tokens
        if novel_tokens & _ACTION_TERMS:
            # Similar wording can still add a distinct executable tactic. Keep
            # that lesson instead of treating broad lexical overlap as identity.
            continue
        if jaccard >= 0.5 and size_ratio >= 0.75:
            return True
    return False


def add_transferable_lessons(path: Path, proposals: Iterable[str], *,
        system_prompts: Sequence[str] = (),
        max_words: int = MAX_MEMORY_WORDS) -> dict[str, object]:
    """Append only lessons that add information beyond prompt guidance and memory."""
    if max_words < 0:
        raise ValueError("memory word limit must be non-negative")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    # Serialize the read, merge and replace across benchmark workers.
    with FileLock(str(target) + ".lock"):
        existing = load_memory(target, max_words=max_words)
        references = [*_knowledge_units("\n".join(system_prompts)),
            *_knowledge_units(existing)]
        added: list[str] = []
        duplicates: list[str] = []
        for raw in proposals:
            lesson = " ".join(str(raw or "").strip().split())
            lesson = re.sub(r"^(?:[-*+] |\d+[.)] )", "", lesson).strip()
            if not lesson:
                continue
            if _semantically_duplicate(lesson, [*references, *added]):
                duplicates.append(lesson)
            else:
                added.append(lesson)
        combined = existing.strip()
        if added:
            addition = "\n".join(f"- {lesson}" for lesson in added)
            combined = f"{combined}\n{addition}" if combined else addition
        normalized = _bounded_markdown_memory(combined, max_words)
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
    persisted = set(_knowledge_entries(normalized))
    return {"memory": normalized,
        "added_lessons": [lesson for lesson in added if lesson in persisted],
        "duplicate_lessons": duplicates}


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
