"""Validated, episode-scoped strategic memory with atomic updates."""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import math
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
_SPATIAL_IDENTITY_STATUS = re.compile(
    r"\bidentity\s*:\s*(confirmed|uncertain)\b", re.I)


def validate_spatial_identity_updates(updates: Any,
        current_memory: Any = (), *, known_observation_ids: Any = (),
        interaction_outcome_ids: Any = (), game_rules: str = "") -> None:
    """Require typed, trace-linkable identity evidence on spatial updates."""
    existing = {entry.get("id"): entry for entry in current_memory
        if isinstance(entry, Mapping)}
    observations = {str(value) for value in known_observation_ids if value}
    interactions = {str(value) for value in interaction_outcome_ids if value}
    for operation in updates if isinstance(updates, (list, tuple)) else ():
        if not isinstance(operation, Mapping):
            continue
        if operation.get("op") == "REMOVE":
            existing.pop(operation.get("entry_id"), None)
            continue
        entry_id = operation.get("id", operation.get("entry_id"))
        prior = existing.get(entry_id, {})
        category = operation.get("category", prior.get("category"))
        content = operation.get("content", prior.get("content", ""))
        if category != "SPATIAL" or not isinstance(content, str):
            continue
        status_match = _SPATIAL_IDENTITY_STATUS.search(content)
        evidence = re.search(r"\bevidence\s*:\s*(RULE|LABEL|CONTINUITY|INTERACTION|OBSERVATION)\b"
            r"\s*([^\n]*)", content, re.I)
        if not status_match or not evidence:
            raise ValueError("SPATIAL notes require Identity: CONFIRMED or UNCERTAIN and "
                "typed Evidence: RULE, LABEL, CONTINUITY, INTERACTION or OBSERVATION")
        status = status_match.group(1).upper()
        evidence_type = evidence.group(1).upper()
        details = evidence.group(2)
        if status == "CONFIRMED" and evidence_type == "OBSERVATION":
            raise ValueError("a screenshot alone cannot confirm a SPATIAL object role")
        if evidence_type == "RULE":
            quoted_rule = re.search(r"(?:quote|text)\s*=\s*['\"]([^'\"]+)['\"]",
                details, re.I)
            if (not quoted_rule or not game_rules or
                    quoted_rule.group(1).casefold() not in game_rules.casefold()):
                raise ValueError("RULE identity evidence must quote a matching game rule")
        elif evidence_type in {"LABEL", "OBSERVATION"}:
            observation_id = re.search(r"\b(?:observation_id|observation_ids)\s*=\s*([\w:.-]+)",
                details, re.I)
            if (not observation_id or observation_id.group(1) not in observations):
                raise ValueError("visual identity evidence must reference a current observation")
            if evidence_type == "LABEL" and not re.search(r"\blabel\s*=\s*\S", details, re.I):
                raise ValueError("LABEL identity evidence must include the visible label")
        elif evidence_type == "CONTINUITY":
            listed = re.search(r"\b(?:observation_ids|observations)\s*=\s*([\w:., -]+)",
                details, re.I)
            ids = [item.strip() for item in listed.group(1).split(",") if item.strip()] \
                if listed else []
            if len(ids) < 2 or not set(ids) <= observations:
                raise ValueError("CONTINUITY identity evidence requires two current observation IDs")
        elif evidence_type == "INTERACTION":
            execution_id = re.search(r"\bexecution_id\s*=\s*([\w:.-]+)", details, re.I)
            if (not execution_id or execution_id.group(1) not in interactions or
                    not re.search(r"\bobjective_change\s*=\s*\S", details, re.I)):
                raise ValueError("INTERACTION identity evidence requires a recorded execution "
                    "with an objective outcome")
        prior_status = _SPATIAL_IDENTITY_STATUS.search(str(prior.get("content", "")))
        if (status == "CONFIRMED" and prior_status and
                prior_status.group(1).upper() == "UNCERTAIN" and
                evidence_type != "INTERACTION"):
            raise ValueError("promoting an uncertain role to confirmed requires interaction evidence")
        operation_type = operation.get("op")
        if operation_type == "MERGE":
            for source_id in operation.get("entry_ids", ()):
                existing.pop(source_id, None)
            existing[operation.get("id")] = {"category": operation.get("category"),
                "content": operation.get("content", "")}
        elif operation_type == "ADD":
            existing[operation.get("id")] = {"category": operation.get("category"),
                "content": operation.get("content", "")}
        elif operation_type == "UPDATE":
            staged = dict(prior)
            if "category" in operation:
                staged["category"] = operation["category"]
            if "content" in operation:
                staged["content"] = operation["content"]
            existing[operation.get("entry_id")] = staged


def _word_count(text: str) -> int:
    return len(text.split())


def confirmed_lesson_entry_ids(memory: Any, provenance: Any, *, enforce_budget=True) -> set[str]:
    """Return entries matching internally recorded completed-action proof."""
    entries = {entry["id"]: entry for entry in
        validate_episode_memory(memory, enforce_budget=enforce_budget)}
    confirmed: set[str] = set()
    for proof in provenance if isinstance(provenance, (list, tuple)) else ():
        if not isinstance(proof, Mapping):
            continue
        entry_id = proof.get("entry_id")
        if not isinstance(entry_id, str):
            continue
        entry = entries.get(entry_id)
        evidence = proof.get("objective_evidence")
        if (entry is None or entry["category"] != "TECHNIQUES" or
                proof.get("execution_status") != "completed" or
                not isinstance(proof.get("action_id"), str) or not proof["action_id"] or
                not isinstance(proof.get("measurement_request_id"), str) or
                not proof["measurement_request_id"] or
                proof.get("verified_content") != entry["content"] or
                not isinstance(evidence, Mapping)):
            continue
        def valid_change(value: Any) -> bool:
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                return False
            try:
                return math.isfinite(value)
            except OverflowError:
                return False

        has_correlated_value = any(
            isinstance(evidence.get(kind), Mapping) and any(
                isinstance(name, str) and bool(name.strip()) and valid_change(value)
                for name, value in evidence[kind].items())
            for kind in ("indicators", "resources"))
        if has_correlated_value:
            confirmed.add(entry_id)
    return confirmed


def _objective_relevance(content: str, objective: str) -> int:
    objective_words = {word for word in re.findall(r"[a-z0-9]+", objective.casefold())
        if len(word) > 2}
    content_words = set(re.findall(r"[a-z0-9]+", content.casefold()))
    return len(objective_words & content_words)


def _spatial_compaction_priority(entry: Mapping[str, Any], objective: str,
        recency: Mapping[str, int]) -> tuple[int, int, int]:
    """Rank player state, objective-relevant targets and then recent evidence."""
    content = str(entry.get("content") or "")
    match = re.search(r"\btarget=([^;\n]+)", content, re.I)
    target = " ".join(match.group(1).casefold().split()) if match else ""
    player = int(target in {"player", "avatar", "controlled player", "controlled character"})
    objective_words = set(re.findall(r"[a-z0-9]+", str(objective or "").casefold()))
    target_words = set(re.findall(r"[a-z0-9]+", target))
    relevant = int(bool(target and (target in str(objective or "").casefold() or
        target_words.intersection(objective_words))))
    return player, relevant, int(recency.get(str(entry.get("id")), -1))


def _is_structured_spatial_record(content: str) -> bool:
    return bool(re.fullmatch(
        r"(?:SPATIAL:\s*)?target=[^;\n]{1,100};\s*coordinates=\(\s*"
        r"(?:0(?:\.\d+)?|1(?:\.0+)?),\s*(?:0(?:\.\d+)?|1(?:\.0+)?)"
        r"\s*\);\s*persistence=(?:moving|persistent);\s*evidence=[^\n]{3,240}",
        str(content or ""), re.I))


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


def validate_episode_memory(memory: Any, *, enforce_budget=True) -> list[dict[str, str]]:
    if not isinstance(memory, (list, tuple)):
        raise ValueError("episode memory must be an array")
    entries = [_validated_entry(item) for item in memory]
    ids = [entry["id"] for entry in entries]
    if len(ids) != len(set(ids)):
        raise ValueError("episode memory IDs must be unique")
    if enforce_budget:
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
    spatial_touch_order: list[str] = []

    def mark_spatial_touched(entry_id: str) -> None:
        if entry_id in spatial_touch_order:
            spatial_touch_order.remove(entry_id)
        spatial_touch_order.append(entry_id)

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
                mark_spatial_touched(entry["id"])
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
                mark_spatial_touched(entry_id)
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
                mark_spatial_touched(merged["id"])
        else:
            raise ValueError(f"unsupported memory operation: {op}")

    if spatial_replaced:
        staged = [entry for entry in staged
                  if entry["category"] != "SPATIAL" or entry["id"] in spatial_touched or
                  entry["id"].startswith("v6-spatial-")]
        latest_by_target: dict[str, dict[str, str]] = {}
        touch_rank = {entry_id: index for index, entry_id in
                      enumerate(spatial_touch_order)}
        for position, entry in enumerate(staged):
            if entry["category"] != "SPATIAL":
                continue
            match = re.search(r"\btarget=([^;\n]+)", entry["content"], re.I)
            if not match:
                continue
            target = " ".join(match.group(1).casefold().split())
            previous = latest_by_target.get(target)
            rank = (int(entry["id"] in touch_rank),
                    touch_rank.get(entry["id"], position), position)
            if previous is None:
                latest_by_target[target] = entry
                continue
            previous_position = staged.index(previous)
            previous_rank = (int(previous["id"] in touch_rank),
                touch_rank.get(previous["id"], previous_position), previous_position)
            if rank > previous_rank:
                latest_by_target[target] = entry
        retained_spatial_ids = {entry["id"] for entry in latest_by_target.values()}
        staged = [entry for entry in staged if entry["category"] != "SPATIAL" or
            not re.search(r"\btarget=([^;\n]+)", entry["content"], re.I) or
            entry["id"] in retained_spatial_ids]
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
        memory: Any, updates: Any, *, max_words: int | None = None,
        strategic_objective: str = "", evidence_entry_ids: Any = ()
        ) -> tuple[list[dict[str, str]], dict[str, Any]]:
    """Atomically apply updates, compacting touched entries only on overflow.

    Allocate category budgets across old and new entries by confirmed evidence,
    objective relevance, then recency. The returned complete memory snapshot can
    be committed as one transaction.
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
    evidence_ids = set(evidence_entry_ids or ())

    def entry_priority(entry: Mapping[str, str], original_index: int) -> tuple[int, int, int]:
        entry_id = entry["id"]
        recency = (touch_rank[entry_id] if entry_id in touch_rank else
            -len(staged) + original_index)
        return (int(entry_id in evidence_ids),
            _objective_relevance(entry["content"], strategic_objective), recency)

    def spatial_recency(rows: list[dict[str, str]]) -> dict[str, int]:
        base = len(rows)
        return {entry["id"]: (base + touch_rank[entry["id"]]
            if entry["id"] in touch_rank else index)
            for index, entry in enumerate(rows)}

    compacted_ids: list[str] = []
    dropped_ids: list[str] = []
    result = list(staged)
    for category, budget in CATEGORY_WORD_BUDGETS.items():
        category_entries = [entry for entry in result if entry["category"] == category]
        total = sum(_word_count(entry["content"]) for entry in category_entries)
        if total <= budget:
            continue
        if category == "SPATIAL":
            rank = spatial_recency(category_entries)
            structured = [entry for entry in category_entries
                if _is_structured_spatial_record(entry["content"])]
            unstructured = [entry for entry in category_entries
                if not _is_structured_spatial_record(entry["content"])]
            prioritized = sorted(structured, key=lambda entry:
                _spatial_compaction_priority(entry, strategic_objective, rank), reverse=True)
            kept_ids: set[str] = set()
            available = budget
            for entry in prioritized:
                words = _word_count(entry["content"])
                if words <= available:
                    kept_ids.add(entry["id"])
                    available -= words
                else:
                    dropped_ids.append(entry["id"])
            untouched = [entry for entry in unstructured if entry["id"] not in touch_rank]
            available -= sum(_word_count(entry["content"]) for entry in untouched)
            kept_unstructured = list(untouched)
            touched_entries = sorted(
                (entry for entry in unstructured if entry["id"] in touch_rank),
                key=lambda entry: touch_rank[entry["id"]], reverse=True)
            for entry in touched_entries:
                if available <= 0:
                    dropped_ids.append(entry["id"])
                    continue
                words = _word_count(entry["content"])
                content = (entry["content"] if words <= available else
                    _fit_memory_note(entry["content"], available))
                if content:
                    kept_unstructured.append({**entry, "content": content})
                    if content != entry["content"]:
                        compacted_ids.append(entry["id"])
                    available -= _word_count(content)
                else:
                    dropped_ids.append(entry["id"])
            kept_ids.update(entry["id"] for entry in kept_unstructured)
            result = [entry for entry in result if entry["category"] != category or
                entry["id"] in kept_ids]
            replacements = {entry["id"]: entry for entry in kept_unstructured}
            result = [replacements.get(entry["id"], entry) for entry in result]
            continue
        indexed = {entry["id"]: index for index, entry in enumerate(result)}
        prioritized = sorted(category_entries, key=lambda entry:
            entry_priority(entry, indexed[entry["id"]]), reverse=True)
        available = budget
        kept: list[dict[str, str]] = []
        for entry in prioritized:
            words = _word_count(entry["content"])
            if words <= available:
                kept.append(entry)
                available -= words
                continue
            content = _fit_memory_note(entry["content"], available)
            if content:
                kept.append({**entry, "content": content})
                compacted_ids.append(entry["id"])
                available -= _word_count(content)
            else:
                dropped_ids.append(entry["id"])
        kept_by_id = {entry["id"]: entry for entry in kept}
        result = [kept_by_id.get(entry["id"], entry) for entry in result
            if entry["category"] != category or entry["id"] in kept_by_id]
    final = validate_episode_memory(result)
    if max_words is not None:
        limit = max(0, int(max_words))
        total = sum(_word_count(entry["content"]) for entry in final)
        if total > limit:
            # Keep the player and objective-relevant spatial records first,
            # preserve durable findings next, then spend remaining words on
            # newer incidental spatial observations.
            spatial = [entry for entry in final if entry["category"] == "SPATIAL"]
            ordinary = [entry for entry in final if entry["category"] != "SPATIAL"]
            rank = {entry_id: index for index, entry_id in enumerate(touch_order)}
            spatial_recency_rank = spatial_recency(spatial)
            spatial.sort(key=lambda entry: _spatial_compaction_priority(
                entry, strategic_objective, spatial_recency_rank), reverse=True)
            indexed = {entry["id"]: index for index, entry in enumerate(final)}
            ordinary.sort(key=lambda entry: entry_priority(entry,
                indexed[entry["id"]]), reverse=True)
            important_spatial = [entry for entry in spatial
                if _spatial_compaction_priority(entry, strategic_objective,
                    spatial_recency_rank)[:2] != (0, 0)]
            incidental_spatial = [entry for entry in spatial if entry not in important_spatial]
            kept: list[dict[str, str]] = []
            remaining = limit
            for entry in important_spatial:
                words = _word_count(entry["content"])
                if words <= remaining:
                    kept.append(entry)
                    remaining -= words
                else:
                    dropped_ids.append(entry["id"])
            for entry in ordinary:
                words = _word_count(entry["content"])
                if words <= remaining:
                    kept.append(entry)
                    remaining -= words
                elif remaining > 0:
                    content = _fit_memory_note(entry["content"], remaining)
                    if content:
                        kept.append({**entry, "content": content})
                        compacted_ids.append(entry["id"])
                        remaining -= _word_count(content)
                    else:
                        dropped_ids.append(entry["id"])
                else:
                    dropped_ids.append(entry["id"])
            for entry in incidental_spatial:
                words = _word_count(entry["content"])
                if words <= remaining:
                    kept.append(entry)
                    remaining -= words
                else:
                    dropped_ids.append(entry["id"])
            final = validate_episode_memory(kept)
    return final, {"compacted_entry_ids": compacted_ids,
        "omitted_entry_ids": dropped_ids,
        "final_total_word_count": sum(_word_count(entry["content"]) for entry in final),
        "final_word_counts": {category: sum(_word_count(entry["content"])
            for entry in final if entry["category"] == category)
            for category in CATEGORY_WORD_BUDGETS}}


def expire_spatial_memory(memory: Any) -> list[dict[str, str]]:
    """Return durable episode memory after a scene transition."""
    return [entry for entry in validate_episode_memory(memory)
            if entry["category"] != "SPATIAL"]


def format_episode_memory(memory: Any, *, include_metadata: bool = True) -> str:
    """Render episode memory, optionally omitting record IDs and category wrappers."""
    entries = validate_episode_memory(memory)
    if not entries:
        return "None yet"
    if not include_metadata:
        return "\n".join(json.dumps(entry["content"], ensure_ascii=False)
                         for entry in entries)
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
            "removes its source entries before adding the merged entry; ordinary SPATIAL "
            "updates replace the previous snapshot, while V6 structured records update "
            "by target identity. The final "
            "batch commits atomically; if it overflows, runtime trims or omits "
            "ordinary touched notes at word boundaries. V6 spatial records are kept "
            "or dropped whole if the 30-word budget overflows. Keep facts concise "
            "so qualifiers are not lost.")


def legacy_findings_updates(memory: Any, findings: str, *, max_words: int | None = None
                            ) -> list[dict[str, str]]:
    """Translate pre-V5 labelled findings into stable structured entries."""
    entries = validate_episode_memory(memory)
    if not isinstance(findings, str) or not findings.strip():
        return []
    labels = {"MECHANICS": "MECHANICS", "TECHNIQUES": "TECHNIQUES",
              "EFFECTIVE": "TECHNIQUES", "FAILURES": "FAILURES",
              "INEFFECTIVE": "FAILURES", "SPATIAL": "SPATIAL"}
    buckets: dict[str, list[str]] = {}
    spatial_records: dict[str, str] = {}
    structured_spatial_identity: str | None = None
    consumed_words = 0
    current: str | None = None
    saw_category_label = False
    for line in findings.splitlines():
        match = re.match(r"^\s*([A-Za-z_]+):\s*(.*)$", line)
        if match:
            saw_category_label = True
            label = match.group(1).upper()
            current = labels.get(label)
            if current:
                content = match.group(2).strip()
                if label == "SPATIAL":
                    structured = re.fullmatch(
                        r"target=(?P<target>[^;\n]{1,100});\s*"
                        r"coordinates=\(\s*(?P<x>(?:0(?:\.\d+)?|1(?:\.0+)?))\s*,\s*"
                        r"(?P<y>(?:0(?:\.\d+)?|1(?:\.0+)?))\s*\);\s*"
                        r"persistence=(?P<persistence>moving|persistent);\s*"
                        r"evidence=(?P<evidence>[^\n]{3,240})", content, re.I)
                    if structured:
                        target = " ".join(structured.group("target").casefold().split())
                        identity = hashlib.sha256(target.encode("utf-8")).hexdigest()[:20]
                        record = (f"SPATIAL: target={structured.group('target').strip()}; "
                            f"coordinates=({structured.group('x')},{structured.group('y')}); "
                            f"persistence={structured.group('persistence').lower()}; "
                            f"evidence={structured.group('evidence').strip()}")
                        record_words = len(record.split())
                        if max_words is None or consumed_words + record_words <= max_words:
                            spatial_records[identity] = record
                            consumed_words += record_words
                            structured_spatial_identity = identity
                        else:
                            structured_spatial_identity = None
                    else:
                        buckets.setdefault(current, []).append(content)
                        structured_spatial_identity = None
                else:
                    if content:
                        buckets.setdefault(current, []).append(content)
                    structured_spatial_identity = None
        elif current and line.strip():
            if current == "SPATIAL" and structured_spatial_identity is not None:
                # Wrapped V6 evidence belongs to the preceding target record;
                # never create a parallel legacy-SPATIAL note from a continuation.
                prior = spatial_records[structured_spatial_identity]
                continuation = " ".join(line.strip().split())
                updated = prior + " " + continuation
                if (len(updated.split()) <= CATEGORY_WORD_BUDGETS["SPATIAL"] and
                        (max_words is None or consumed_words - len(prior.split()) + len(
                            updated.split()) <= max_words)):
                    consumed_words += len(updated.split()) - len(prior.split())
                    spatial_records[structured_spatial_identity] = updated
            else:
                buckets[current].append(line.strip())
    if not buckets and not spatial_records and not saw_category_label:
        buckets["MECHANICS"] = [findings.strip()]
    replacement_categories = set(buckets)
    if spatial_records:
        replacement_categories.add("SPATIAL")
    updates: list[dict[str, str]] = [
        {"op": "REMOVE", "entry_id": entry["id"]}
        for entry in entries if entry["id"].startswith("legacy-") and
        entry["category"] in replacement_categories]
    existing_spatial = {entry["id"]: entry for entry in entries
        if entry["id"].startswith("v6-spatial-") and entry["category"] == "SPATIAL"}
    for identity, content in spatial_records.items():
        entry_id = f"v6-spatial-{identity}"
        if entry_id in existing_spatial:
            updates.append({"op": "UPDATE", "entry_id": entry_id, "content": content})
        else:
            updates.append({"op": "ADD", "id": entry_id,
                "category": "SPATIAL", "content": content})
    for category, lines in buckets.items():
        content = " ".join(" ".join(lines).split())
        budget = CATEGORY_WORD_BUDGETS[category]
        remaining = budget if max_words is None else min(budget, max(0, max_words - consumed_words))
        content = " ".join(content.split()[:remaining])
        if not content:
            continue
        consumed_words += len(content.split())
        updates.append({"op": "ADD", "id": f"legacy-{category.lower()}",
                        "category": category, "content": content})
    return updates
