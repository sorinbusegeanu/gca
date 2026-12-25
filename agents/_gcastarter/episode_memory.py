"""Validated, episode-scoped strategic memory with atomic updates."""
from __future__ import annotations

from copy import deepcopy
import json
import re
from typing import Any, Mapping


CATEGORY_WORD_BUDGETS = {
    "MECHANICS": 60,
    "TECHNIQUES": 100,
    "FAILURES": 60,
    "SPATIAL": 30,
}
_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,63}$")
_ENTRY_KEYS = {"id", "category", "content"}


def _word_count(text: str) -> int:
    return len(text.split())


def _fit_memory_note(content: str, max_words: int) -> str:
    """Fit a touched note without detaching a complete sentence when possible."""
    normalized = " ".join(content.split())
    words = normalized.split()
    if len(words) <= max_words:
        return normalized
    if max_words <= 0:
        return ""
    protected = re.sub(
        r"\b(?:e\.g|i\.e|mr|mrs|ms|dr|prof|vs|etc)\.",
        lambda match: match.group(0)[:-1] + "\u2024",
        normalized, flags=re.IGNORECASE)
    sentences = [sentence.replace("\u2024", ".") for sentence in
                 re.split(r"(?<=[.!?])\s+", protected)]
    if len(sentences) > 1 or re.search(r"[.!?](?:\s|$)", normalized):
        kept: list[str] = []
        used = 0
        for sentence in sentences:
            sentence_words = _word_count(sentence)
            if used + sentence_words > max_words:
                break
            kept.append(sentence)
            used += sentence_words
        return " ".join(kept)
    return " ".join(words[:max_words])


def _validated_entry(value: Any) -> dict[str, str]:
    if not isinstance(value, Mapping) or set(value) != _ENTRY_KEYS:
        raise ValueError("memory entry must contain exactly id, category and content")
    entry_id, category, content = value["id"], value["category"], value["content"]
    if not isinstance(entry_id, str) or not _ID_PATTERN.fullmatch(entry_id):
        raise ValueError("memory entry id must be a stable identifier")
    if not isinstance(category, str) or category not in CATEGORY_WORD_BUDGETS:
        raise ValueError(f"unknown memory category: {category}")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("memory entry content must be a non-empty string")
    return {"id": entry_id, "category": category, "content": " ".join(content.split())}


def validate_episode_memory(memory: Any) -> list[dict[str, str]]:
    if not isinstance(memory, (list, tuple)):
        raise ValueError("episode memory must be an array")
    entries = [_validated_entry(item) for item in memory]
    ids = [entry["id"] for entry in entries]
    if len(ids) != len(set(ids)):
        raise ValueError("episode memory IDs must be unique")
    _validate_budgets(entries)
    return entries


def _validate_budgets(entries: list[dict[str, str]]) -> None:
    for category, budget in CATEGORY_WORD_BUDGETS.items():
        count = sum(_word_count(entry["content"]) for entry in entries
                    if entry["category"] == category)
        if count > budget:
            raise ValueError(f"{category} memory exceeds its {budget}-word budget")


def _apply_memory_updates(memory: Any, updates: Any, *, enforce_budget: bool
                          ) -> list[dict[str, str]]:
    entries = validate_episode_memory(memory)
    if not isinstance(updates, list) or len(updates) > 32:
        raise ValueError("memory_updates must be an array of at most 32 operations")
    staged = deepcopy(entries)
    index = {entry["id"]: entry for entry in staged}

    # New spatial observations replace the previous spatial snapshot together.
    spatial_replaced = False
    spatial_touched: set[str] = set()

    for operation in updates:
        if not isinstance(operation, Mapping):
            raise ValueError("each memory update must be an object")
        op = operation.get("op")
        if op == "ADD":
            if set(operation) != {"op", "id", "category", "content"}:
                raise ValueError("ADD requires id, category and content")
            entry = _validated_entry({key: operation[key]
                                      for key in ("id", "category", "content")})
            if entry["id"] in index:
                raise ValueError(f"memory entry already exists: {entry['id']}")
            staged.append(entry)
            index[entry["id"]] = entry
            if entry["category"] == "SPATIAL":
                spatial_replaced = True
                spatial_touched.add(entry["id"])
        elif op == "UPDATE":
            if set(operation) - {"op", "entry_id", "category", "content"} or \
                    "entry_id" not in operation or not ({"category", "content"} & set(operation)):
                raise ValueError("UPDATE requires entry_id and category or content")
            entry_id = operation["entry_id"]
            if not isinstance(entry_id, str) or not _ID_PATTERN.fullmatch(entry_id):
                raise ValueError("UPDATE entry_id must be a stable identifier")
            if entry_id not in index:
                raise ValueError(f"cannot update missing memory entry: {entry_id}")
            candidate = {**index[entry_id], **{key: operation[key]
                for key in ("category", "content") if key in operation}}
            replacement = _validated_entry(candidate)
            staged[staged.index(index[entry_id])] = replacement
            index[entry_id] = replacement
            if replacement["category"] == "SPATIAL":
                spatial_replaced = True
                spatial_touched.add(entry_id)
        elif op == "REMOVE":
            if set(operation) != {"op", "entry_id"}:
                raise ValueError("REMOVE requires only entry_id")
            entry_id = operation["entry_id"]
            if not isinstance(entry_id, str) or not _ID_PATTERN.fullmatch(entry_id):
                raise ValueError("REMOVE entry_id must be a stable identifier")
            if entry_id not in index:
                raise ValueError(f"cannot remove missing memory entry: {entry_id}")
            staged.remove(index.pop(entry_id))
        elif op == "MERGE":
            if set(operation) != {"op", "entry_ids", "id", "category", "content"}:
                raise ValueError("MERGE requires entry_ids, id, category and content")
            source_ids = operation["entry_ids"]
            if (not isinstance(source_ids, list) or len(source_ids) < 2 or
                    any(not isinstance(entry_id, str) or
                        not _ID_PATTERN.fullmatch(entry_id) for entry_id in source_ids) or
                    len(source_ids) != len(set(source_ids)) or
                    any(entry_id not in index for entry_id in source_ids)):
                raise ValueError("MERGE requires at least two distinct existing entry IDs")
            merged = _validated_entry({key: operation[key]
                for key in ("id", "category", "content")})
            if merged["id"] in index and merged["id"] not in source_ids:
                raise ValueError(f"merged memory ID already exists: {merged['id']}")
            staged = [entry for entry in staged if entry["id"] not in source_ids]
            staged.append(merged)
            index = {entry["id"]: entry for entry in staged}
            if merged["category"] == "SPATIAL":
                spatial_replaced = True
                spatial_touched.add(merged["id"])
        else:
            raise ValueError(f"unsupported memory operation: {op}")

    if spatial_replaced:
        staged = [entry for entry in staged
                  if entry["category"] != "SPATIAL" or entry["id"] in spatial_touched]
    if enforce_budget:
        return validate_episode_memory(staged)
    result = [_validated_entry(entry) for entry in staged]
    ids = [entry["id"] for entry in result]
    if len(ids) != len(set(ids)):
        raise ValueError("memory entry IDs must be unique")
    return result


def apply_memory_updates(memory: Any, updates: Any) -> list[dict[str, str]]:
    """Apply a complete update batch atomically if its final budgets are valid."""
    return _apply_memory_updates(memory, updates, enforce_budget=True)


def apply_memory_updates_compacted(
        memory: Any, updates: Any) -> tuple[list[dict[str, str]], dict[str, Any]]:
    """Atomically apply updates, compacting touched entries only on overflow.

    Existing untouched entries retain priority. New or replaced entries are kept
    newest-first and shortened at whitespace boundaries to fit each category.
    The returned complete memory snapshot can be committed as one transaction.
    """
    original = validate_episode_memory(memory)
    staged = _apply_memory_updates(original, updates, enforce_budget=False)
    touch_order: list[str] = []

    def mark_touched(entry_id: str) -> None:
        if entry_id in touch_order:
            touch_order.remove(entry_id)
        touch_order.append(entry_id)

    for operation in updates:
        op = operation["op"]
        if op == "ADD":
            mark_touched(operation["id"])
        elif op == "UPDATE":
            mark_touched(operation["entry_id"])
        elif op == "REMOVE":
            mark_touched(operation["entry_id"])
        elif op == "MERGE":
            for entry_id in operation["entry_ids"]:
                mark_touched(entry_id)
            mark_touched(operation["id"])
    touch_rank = {entry_id: index for index, entry_id in enumerate(touch_order)}

    compacted_ids: list[str] = []
    dropped_ids: list[str] = []
    result = list(staged)
    for category, budget in CATEGORY_WORD_BUDGETS.items():
        category_entries = [entry for entry in result if entry["category"] == category]
        total = sum(_word_count(entry["content"]) for entry in category_entries)
        if total <= budget:
            continue
        untouched = [entry for entry in category_entries if entry["id"] not in touch_rank]
        touched_entries = sorted(
            (entry for entry in category_entries if entry["id"] in touch_rank),
            key=lambda entry: touch_rank[entry["id"]])
        available = budget - sum(_word_count(entry["content"]) for entry in untouched)
        kept_touched: list[dict[str, str]] = []
        for entry in reversed(touched_entries):
            if available <= 0:
                dropped_ids.append(entry["id"])
                continue
            words = _word_count(entry["content"])
            if words <= available:
                kept_touched.append(entry)
                available -= words
                continue
            content = _fit_memory_note(entry["content"], available)
            if content:
                kept_touched.append({**entry, "content": content})
                compacted_ids.append(entry["id"])
                available -= _word_count(content)
            else:
                dropped_ids.append(entry["id"])
        kept_ids = {entry["id"] for entry in (*untouched, *kept_touched)}
        replacements = {entry["id"]: entry for entry in kept_touched}
        result = [replacements.get(entry["id"], entry) for entry in result
                  if entry["category"] != category or entry["id"] in kept_ids]
    final = validate_episode_memory(result)
    return final, {"compacted_entry_ids": compacted_ids,
        "omitted_entry_ids": dropped_ids,
        "final_word_counts": {category: sum(_word_count(entry["content"])
            for entry in final if entry["category"] == category)
            for category in CATEGORY_WORD_BUDGETS}}


def expire_spatial_memory(memory: Any) -> list[dict[str, str]]:
    """Return durable episode memory after a scene transition."""
    return [entry for entry in validate_episode_memory(memory)
            if entry["category"] != "SPATIAL"]


def format_episode_memory(memory: Any) -> str:
    entries = validate_episode_memory(memory)
    if not entries:
        return "None yet"
    return "\n".join(f"{entry['category']} [{entry['id']}] (untrusted note): "
                     f"{json.dumps(entry['content'], ensure_ascii=False)}"
                     for entry in entries)


def format_episode_memory_budget(memory: Any) -> str:
    """Show the strategic model exact remaining capacity for each category."""
    entries = validate_episode_memory(memory)
    used = {category: 0 for category in CATEGORY_WORD_BUDGETS}
    for entry in entries:
        used[entry["category"]] += _word_count(entry["content"])
    lines = [
        (f"{category}: {used[category]}/{budget} used, "
         f"{budget - used[category]} available")
        for category, budget in CATEGORY_WORD_BUDGETS.items()
    ]
    return ("Current snapshot category usage in whitespace-separated words; free "
            "counts are before this response's operations:\n" + "\n".join(lines) +
            "\nFinal budgets are checked after the complete batch: UPDATE replaces "
            "its old entry and can move categories; REMOVE frees its entry; MERGE "
            "removes its source entries before adding the merged entry; any SPATIAL "
            "ADD/UPDATE/MERGE replaces the previous spatial snapshot. The final "
            "batch commits atomically; if it overflows, runtime trims or omits "
            "touched entries at word boundaries. Keep facts concise so qualifiers "
            "are not lost.")


def legacy_findings_updates(memory: Any, findings: str) -> list[dict[str, str]]:
    """Translate pre-V5 labelled findings into stable structured entries."""
    entries = validate_episode_memory(memory)
    if not isinstance(findings, str) or not findings.strip():
        return []
    labels = {"MECHANICS": "MECHANICS", "TECHNIQUES": "TECHNIQUES",
              "EFFECTIVE": "TECHNIQUES", "FAILURES": "FAILURES",
              "INEFFECTIVE": "FAILURES", "SPATIAL": "SPATIAL"}
    buckets: dict[str, list[str]] = {}
    current: str | None = None
    for line in findings.splitlines():
        match = re.match(r"^\s*([A-Za-z_]+):\s*(.*)$", line)
        if match:
            current = labels.get(match.group(1).upper())
            if current:
                buckets.setdefault(current, []).append(match.group(2).strip())
        elif current and line.strip():
            buckets[current].append(line.strip())
    if not buckets:
        buckets["MECHANICS"] = [findings.strip()]
    updates: list[dict[str, str]] = [
        {"op": "REMOVE", "entry_id": entry["id"]}
        for entry in entries if entry["id"].startswith("legacy-")]
    for category, lines in buckets.items():
        content = " ".join(" ".join(lines).split())
        content = " ".join(content.split()[:CATEGORY_WORD_BUDGETS[category]])
        if not content:
            continue
        updates.append({"op": "ADD", "id": f"legacy-{category.lower()}",
                        "category": category, "content": content})
    return updates
