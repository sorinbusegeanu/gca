"""Validated, episode-scoped strategic memory with atomic updates."""
from __future__ import annotations

from copy import deepcopy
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


def apply_memory_updates(memory: Any, updates: Any) -> list[dict[str, str]]:
    """Apply a complete update batch to a copy and return it only if all checks pass."""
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
    result = validate_episode_memory(staged)
    return result


def expire_spatial_memory(memory: Any) -> list[dict[str, str]]:
    """Return durable episode memory after a scene transition."""
    return [entry for entry in validate_episode_memory(memory)
            if entry["category"] != "SPATIAL"]


def format_episode_memory(memory: Any) -> str:
    entries = validate_episode_memory(memory)
    if not entries:
        return "None yet"
    return "\n".join(f"{entry['category']} [{entry['id']}]: {entry['content']}"
                     for entry in entries)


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
