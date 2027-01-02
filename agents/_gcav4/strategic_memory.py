"""Persistent, non-executable strategic knowledge shared across games."""

from __future__ import annotations

from hashlib import blake2b
import os
from pathlib import Path
import tempfile
import re
from collections.abc import Iterable, Sequence

from filelock import FileLock


DEFAULT_MEMORY_PATH = Path(__file__).with_name("memory.md")
MAX_MEMORY_WORDS = 1200
_GAME_SCOPE = re.compile(r"^\s*(?:[-*+]\s+)?\[game:([a-f0-9]{16})\]\s+")


def game_memory_scope(context):
    game = getattr(context, "game", None)
    identity = getattr(context, "game_id", None) or getattr(game, "game_id", None)
    return (blake2b(str(identity).casefold().encode(), digest_size=8).hexdigest()
        if identity else "")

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
    "a", "an", "and", "as", "at", "be", "by", "can", "for", "from",
    "in", "into", "is", "it", "of", "on", "only", "or", "the", "their", "then",
    "this", "to", "when", "with", "without", "that", "after", "each", "one",
}
_ACTION_TERMS = {"aim", "alternate", "attack", "collect", "dodge", "fire", "hold",
    "interact", "jump", "move", "press", "release", "reverse", "retreat", "switch",
    "target", "turn", "wait"}
_SEMANTIC_POLARITY = {"no", "not", "never", "without", "unless", "avoid", "fail",
    "failed", "failure", "ineffective"}
_SEMANTIC_CONDITIONS = {"if", "when", "before", "after", "until", "while", "once",
    "unless", "only"}
_SEMANTIC_DIRECTIONS = {"left", "right", "up", "down", "north", "south", "east",
    "west", "clockwise", "counterclockwise", "toward", "towards", "away", "forward",
    "backward", "backwards"}
_SEMANTIC_OUTCOMES = {"increase", "increases", "increased", "decrease", "decreases",
    "decreased", "improve", "improves", "improved", "worsen", "worsens", "worsened",
    "success", "successful", "failure", "failed", "win", "wins", "won", "lose", "loses",
    "lost", "gain", "gains", "gained", "loss", "losses", "higher", "lower", "more",
    "less", "low", "high", "empty", "full", "near", "far", "safe", "unsafe"}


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
                max_words: int | None = MAX_MEMORY_WORDS, game_scope: str | None = None) -> str:
    """Read transferable advice, bounded without truncating individual lessons."""
    if max_words is not None and max_words < 0:
        raise ValueError("memory word limit must be non-negative")
    try:
        content = Path(path).read_text(encoding="utf-8").strip()
        if game_scope is not None:
            shared, matching = [], []
            for line in content.splitlines():
                scope = _GAME_SCOPE.match(line)
                if scope is None:
                    shared.append(line)
                elif scope.group(1) == game_scope:
                    matching.append("- " + line[scope.end():])
            content = "\n".join([*matching, "", *shared])
        return content if max_words is None else _bounded_markdown_memory(content, max_words)
    except FileNotFoundError:
        return ""


def _semantic_tokens(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", str(text or "").casefold())
    return {_SEMANTIC_ALIASES.get(word, word) for word in words
        if word not in _SEMANTIC_STOP_WORDS and len(word) > 1}


def _semantic_distinguishers(text: str) -> tuple[object, ...]:
    """Retain ordered meaning-bearing polarity, conditions, direction and outcomes."""
    words = re.findall(r"[a-z0-9]+", str(text or "").casefold())
    polarity = tuple(word for word in words if word in _SEMANTIC_POLARITY)
    directions = tuple(word for word in words if word in _SEMANTIC_DIRECTIONS)
    actions = tuple(word for word in words if word in _ACTION_TERMS)
    outcomes = tuple(word for word in words if word in _SEMANTIC_OUTCOMES)
    conditions: list[str] = []
    for index, word in enumerate(words):
        if word not in _SEMANTIC_CONDITIONS:
            continue
        clause = []
        for part in words[index + 1:]:
            if part in {"then", "but"} or part in _SEMANTIC_CONDITIONS:
                break
            if part not in _SEMANTIC_STOP_WORDS:
                clause.append(_SEMANTIC_ALIASES.get(part, part))
        if clause:
            conditions.append(" ".join(clause))
    outcome_pairs = []
    for match in re.finditer(
            r"\b(increase|increases|increased|decrease|decreases|decreased|"
            r"improve|improves|improved|worsen|worsens|worsened|gain|gains|gained|"
            r"lose|loses|lost)\s+(?:the\s+)?([a-z0-9_-]+)",
            str(text or "").casefold()):
        outcome_pairs.append((match.group(1), match.group(2)))
    for match in re.finditer(
            r"\b([a-z0-9_-]+)\s+(increases?|increased|decreases?|decreased|"
            r"improves?|improved|worsens?|worsened|gains?|gained|loses?|lost)\b",
            str(text or "").casefold()):
        outcome_pairs.append((match.group(2), match.group(1)))
    polarity_scope = []
    for clause in re.split(r"[;.!?]", str(text or "").casefold()):
        clause_words = re.findall(r"[a-z0-9]+", clause)
        clause_polarity = tuple(word for word in clause_words
            if word in _SEMANTIC_POLARITY)
        if not clause_polarity:
            continue
        clause_actions = tuple(word for word in clause_words if word in _ACTION_TERMS)
        clause_targets = tuple(_SEMANTIC_ALIASES.get(word, word) for word in clause_words
            if word not in _SEMANTIC_STOP_WORDS and word not in _SEMANTIC_POLARITY and
            word not in _ACTION_TERMS and word not in _SEMANTIC_OUTCOMES and
            word not in _SEMANTIC_DIRECTIONS)
        polarity_scope.append((clause_polarity, clause_actions, clause_targets))
    return (polarity, tuple(polarity_scope), tuple(conditions), directions, actions, outcomes,
        tuple(outcome_pairs))


def _knowledge_units(content: str) -> list[str]:
    units = []
    for line in str(content or "").splitlines():
        value = re.sub(r"^\s*(?:[-*+] |\d+[.)] )", "", line).strip()
        if not value or re.match(r"^#{1,6}\s", value):
            continue
        units.extend(part.strip() for part in re.split(r"(?<=[.!?;])\s+", value)
                     if part.strip())
    return units


def _knowledge_records(content: str) -> list[tuple[str | None, str]]:
    """Return complete lesson lines with their nearest Markdown heading."""
    records = []
    heading = None
    for line in str(content or "").splitlines():
        if re.match(r"^\s*#{1,6}\s", line):
            heading = line.strip()
            continue
        value = re.sub(r"^\s*(?:[-*+] |\d+[.)] )", "", line).strip()
        if value:
            records.append((heading, " ".join(value.split())))
    return records


def _knowledge_entries(content: str) -> list[str]:
    """Return complete persisted lesson lines without splitting their sentences."""
    return [lesson for _heading, lesson in _knowledge_records(content)]


def _semantically_duplicate(candidate: str, references: Iterable[str]) -> bool:
    def exact_key(value: str) -> str:
        return " ".join(re.findall(r"[a-z0-9]+", str(value or "").casefold()))

    candidate_scope = _GAME_SCOPE.match(candidate)
    scope_id = candidate_scope.group(1) if candidate_scope else None
    references = tuple(reference for reference in references
        if ((match := _GAME_SCOPE.match(reference)) and match.group(1) or None) == scope_id)
    candidate_exact = exact_key(candidate)
    if not candidate_exact:
        return False
    if any(candidate_exact == exact_key(reference) for reference in references):
        return True
    candidate_tokens = _semantic_tokens(candidate)
    if len(candidate_tokens) < 4:
        return False
    candidate_distinguishers = _semantic_distinguishers(candidate)
    for reference in references:
        reference_tokens = _semantic_tokens(reference)
        if len(reference_tokens) < 4:
            continue
        if candidate_distinguishers != _semantic_distinguishers(reference):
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


def _lesson_relevance(lesson: str, principles: Iterable[str]) -> float:
    tokens = _semantic_tokens(lesson)
    return max((len(tokens & _semantic_tokens(principle)) /
        max(1, len(tokens | _semantic_tokens(principle)))
        for principle in principles), default=0.0)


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
        existing = load_memory(target, max_words=None)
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
        existing_records = _knowledge_records(existing)
        candidates = [*existing_records, *((None, lesson) for lesson in added)]
        principles = _knowledge_units("\n".join(system_prompts))
        ranked = sorted(enumerate(candidates), key=lambda pair: (
            int(pair[1][1] in added), _lesson_relevance(pair[1][1], principles), pair[0]),
            reverse=True)
        selected: set[int] = set()
        selected_headings: set[str] = set()
        remaining = max_words
        for index, (_heading, lesson) in ranked:
            heading = candidates[index][0]
            words = len(lesson.split()) + (len(heading.split())
                if heading and heading not in selected_headings else 0)
            if words <= remaining:
                selected.add(index)
                remaining -= words
                if heading:
                    selected_headings.add(heading)
        grouped: dict[str | None, list[str]] = {}
        for index, (heading, lesson) in enumerate(candidates):
            if index not in selected:
                continue
            grouped.setdefault(heading, []).append(lesson)
        normalized_lines = []
        for heading, lessons in grouped.items():
            if heading:
                normalized_lines.append(heading)
            normalized_lines.extend(f"- {lesson}" for lesson in lessons)
        normalized = "\n".join(normalized_lines)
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
