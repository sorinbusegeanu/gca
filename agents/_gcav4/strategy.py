"""Single-flight V9 requests and observation-bound response application."""
import asyncio
import base64
from collections import deque
import copy
from hashlib import blake2b
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import time
from uuid import uuid4

from . import prompt_v8, prompt_v9
from .cpu import movement_bindings


TEXT_INPUT_TOKEN_BUDGET = 3000


class _StrategicRequestDeferred(Exception):
    """Recovery began while an unsent request was being prepared."""


class Strategy:
    def __init__(self, *, max_images=4, prompt_variant="v9"):
        self.inflight = None
        self.source = None
        self.source_frame = None
        self.next_at = 0.0
        self.max_images = max(1, int(max_images))
        self.frames = deque(maxlen=max(32, self.max_images * 8))
        self._prepared_frame_cache = {}
        self.last_frame_at = float("-inf")
        self._last_frame_active = False
        self._context_refill_pending = False
        self.last_applied_request_id = None
        self.outcome_cursor = 0
        self.latest_lifecycle_snapshot = None
        self.context_generation = None
        self.prompt_variant = str(prompt_variant or "v9").casefold()
        if self.prompt_variant not in {"v8", "v9"}:
            raise ValueError(f"unsupported V4 strategic prompt: {prompt_variant}")
        self.initial_wait_started_at = None
        self._completed_obsolete = deque()
        self._recovery_advice = None
        self._last_reassessment_attempt_id = None
        self._schedule_handle = None
        self._publication = None
        self._last_scheduled_observation_id = None

    @property
    def prompt_module(self):
        return prompt_v8 if self.prompt_variant == "v8" else prompt_v9

    @staticmethod
    def _gameplay_feedback(policy, outcome_cursor=None, *, source_observation_id=None,
            source_timestamp_s=None):
        matches = []
        behaviour = policy.behaviour
        effective_priority = getattr(policy.behaviour, "_effective_priority",
            lambda _descriptor, priority: priority)
        visible_counts = {}
        visible_priorities = {}
        for kind, descriptor, objects, priority in behaviour.visible:
            key = kind, tuple(descriptor or ())
            visible_counts[key] = visible_counts.get(key, 0) + len(objects)
            visible_priorities[key] = max(visible_priorities.get(key, 0.0), priority)
        definitions = list((getattr(behaviour, "strategy", None) or {}).get(
            "guidance", ()))
        if not definitions:
            definitions = [{"behaviour": kind, "target": dict(zip(
                ("colour", "shape", "size"), descriptor)), "priority": priority}
                for kind, descriptor, _objects, priority in behaviour.visible]
        seen_definitions = set()
        for definition in definitions:
            kind, target = definition.get("behaviour"), definition.get("target", {})
            descriptor = tuple(target.get(key) for key in ("colour", "shape", "size"))
            key = kind, descriptor
            if not kind or key in seen_definitions:
                continue
            seen_definitions.add(key)
            priority = definition.get("priority", 0.0)
            values = tuple(descriptor or ())
            target_descriptor = {"colour": values[0] if len(values) > 0 else None,
                      "shape": values[1] if len(values) > 1 else None,
                      "size": values[2] if len(values) > 2 else None}
            matches.append({"behaviour": kind, "target_descriptor": target_descriptor,
                "detected_object_count": visible_counts.get(key, 0),
                "raw_detector_match_count": getattr(behaviour, "perception_counts", {}).get(
                    key, {}).get("raw_detector_match_count", 0),
                "actionable_instance_count": getattr(behaviour, "perception_counts", {}).get(
                    key, {}).get("actionable_instance_count", visible_counts.get(key, 0)), "priority":
                    effective_priority(values, visible_priorities.get(key, priority))})
        registered_objects = getattr(policy, "_v9_objects", None)
        if isinstance(registered_objects, dict) and registered_objects:
            matches = []
            for class_id, definition in registered_objects.items():
                descriptor = tuple(definition.get(key)
                    for key in ("colour", "shape", "size"))
                behaviour_name = definition.get("behaviour")
                missing = [key for key in ("colour", "shape", "size", "behaviour", "priority")
                    if key not in definition]
                perception_counts = getattr(behaviour, "perception_counts", {})
                counts = perception_counts.get((behaviour_name, descriptor), {})
                if not counts:
                    compatible_counts = [value for (_kind, detected_descriptor), value
                        in perception_counts.items() if all(expected is None or
                            expected == detected for expected, detected in
                            zip(descriptor, detected_descriptor))]
                    if compatible_counts:
                        counts = {key: max(row.get(key, 0) for row in compatible_counts)
                            for key in ("raw_detector_match_count", "actionable_instance_count")}
                if counts.get("classes"):
                    counts = counts["classes"].get(class_id, {})
                matches.append({"class_id": class_id,
                    "descriptor": {"colour": descriptor[0], "shape": descriptor[1],
                        "size": descriptor[2]},
                    "behaviour": behaviour_name,
                    "raw_detector_match_count": counts.get("raw_detector_match_count", 0),
                    "actionable_instance_count": counts.get("actionable_instance_count", 0),
                    "target_positions_normalized": [[round(obj.point[0] /
                        max(1, behaviour.viewport[0]), 3), round(obj.point[1] /
                        max(1, behaviour.viewport[1]), 3)] for group, identity, instances,
                            _priority in behaviour.visible if group == behaviour_name and
                            identity == descriptor for obj in instances
                            if obj.semantic_class_id in (None, class_id) and
                                not obj.semantic_alternatives],
                    "incomplete": bool(missing), "missing_attributes": missing})
        player = policy.behaviour.player
        selected = getattr(policy.behaviour, "selected_target", None)
        selected_target = None
        if selected is not None:
            kind, semantic, target_id = selected
            class_id = semantic if isinstance(semantic, str) else None
            descriptor = (tuple(registered_objects.get(class_id, {}).get(field)
                for field in ("colour", "shape", "size")) if class_id else semantic)
            current = next((obj for group, identity, objects, _priority in
                policy.behaviour.visible if group == kind and identity == descriptor
                for obj in objects if (not class_id or obj.semantic_class_id == class_id) and
                    (obj.component_id if obj.component_id is not None
                    else obj.id) == target_id), None)
            if current is not None:
                relative = ([round((current.point[0] - player.point[0]) /
                    max(1, policy.behaviour.viewport[0]), 3),
                    round((current.point[1] - player.point[1]) /
                    max(1, policy.behaviour.viewport[1]), 3)] if player else None)
                selected_target = {"behaviour": kind, "target_id": target_id, "class_id": class_id,
                    "target_descriptor": {"colour": descriptor[0],
                        "shape": descriptor[1], "size": descriptor[2]},
                    "position_normalized": [round(current.point[0] /
                        max(1, policy.behaviour.viewport[0]), 3),
                        round(current.point[1] / max(1, policy.behaviour.viewport[1]), 3)],
                    "relative_position_normalized": relative,
                    "priority": effective_priority(descriptor,
                        next((priority for group, identity, _objects, priority
                            in policy.behaviour.visible if group == kind and
                            identity == descriptor), 0))}
        navigation = getattr(policy.behaviour, "navigation_plan", {}) or {}
        mode = navigation.get("mode", "reactive")
        route = navigation.get("route", ())
        if mode == "reactive":
            route_available = True
        else:
            route_available = mode == "astar" and len(route) > 1
        blocked_counts = {}
        for row in getattr(policy.behaviour, "blocked_transition_history", ()):
            key = (row.get("origin"), tuple(row.get("keys", ())))
            blocked_counts[key] = blocked_counts.get(key, 0) + 1
        repeated_blocked = sum(count - 1 for count in blocked_counts.values()
            if count > 1)
        selected_identity = getattr(policy.behaviour, "selected_target", None)
        selected_failures = (policy.behaviour.target_failures.get(selected_identity, 0)
            if selected_identity is not None else 0)
        def flatten_outcomes(record, inherited=None):
            if not isinstance(record, Mapping):
                return []
            context = {**(inherited or {}), **{key: record[key] for key in
                ("action_id", "source_observation_id", "movement_status",
                    "recovery_mode", "evidence_sequence", "measurement_request_id")
                if key in record}}
            if inherited and "_evidence_record_key" in inherited:
                context["_evidence_record_key"] = inherited["_evidence_record_key"]
            nested = record.get("outcomes")
            flattened = []
            if isinstance(nested, (list, tuple)):
                for child in nested:
                    flattened.extend(flatten_outcomes(child, context))
            behaviour = record.get("behaviour")
            outcome = record.get("outcome")
            if behaviour and outcome:
                descriptor = record.get("descriptor", record.get("target_descriptor"))
                if isinstance(descriptor, Mapping):
                    descriptor = (descriptor.get("colour"), descriptor.get("shape"),
                        descriptor.get("size"))
                if isinstance(descriptor, list):
                    descriptor = tuple(descriptor)
                flattened.append({**context, **record, "descriptor": descriptor})
            parent_outcomes = []
            if outcome in {"execution_failed", "execution_unavailable",
                    "blocked_movement", "recovery_started", "recovery_replanned",
                    "gameplay_failure_confirmed", "movement_away", "no_progress"}:
                parent_outcomes.append(outcome)
            for field, label in (("achievement_confirmed", "achievement_confirmed"),
                    ("visual_effect_observed", "visual_effect_observed"),
                    ("effect_inconclusive", "effect_inconclusive"),
                    ("gameplay_failure_confirmed", "gameplay_failure_confirmed")):
                if record.get(field):
                    parent_outcomes.append(label)
            if record.get("blocked"):
                parent_outcomes.append("blocked_movement")
            if record.get("movement_status") == "unreliable_localization":
                parent_outcomes.append("movement_unreliable")
            for parent_outcome in dict.fromkeys(parent_outcomes):
                flattened.append({**context, **record, "behaviour": "execution",
                    "descriptor": None, "outcome": parent_outcome,
                    "_parent_execution": True})
            return flattened

        evidence_records = list(behaviour.evidence)
        sequenced_records = [row for row in evidence_records
            if type(row.get("evidence_sequence")) is int]
        outcome_cursor_end = max((row["evidence_sequence"] for row in sequenced_records),
            default=outcome_cursor if outcome_cursor is not None else 0)
        if outcome_cursor is not None:
            evidence_records = [row for row in evidence_records
                if type(row.get("evidence_sequence")) is int and
                    row["evidence_sequence"] > outcome_cursor]
        evidence = [row for index, record in enumerate(evidence_records) for row in
            flatten_outcomes(record, {"_evidence_record_key":
                record.get("evidence_sequence", index)})]
        # Prefer target-specific child evidence when its parent merely repeats
        # the same action outcome. Keep standalone execution failures and blocks.
        nested_keys = {(str(row.get("action_id") or ""), row.get("outcome"))
            for row in evidence if row.get("behaviour") != "execution"}
        evidence = [row for row in evidence if not (row.get("_parent_execution") and
            (str(row.get("action_id") or ""), row.get("outcome")) in nested_keys)]
        for row in evidence:
            row.pop("_parent_execution", None)
        unique_evidence = []
        seen_evidence = set()
        for row in evidence:
            descriptor = row.get("descriptor")
            if isinstance(descriptor, list):
                descriptor = tuple(descriptor)
            identity = (row.get("_evidence_record_key"), row.get("action_id"),
                row.get("behaviour"), tuple(descriptor or ()), row.get("outcome"),
                row.get("target_id"), row.get("measurement_request_id"))
            if identity not in seen_evidence:
                seen_evidence.add(identity)
                row.pop("_evidence_record_key", None)
                unique_evidence.append(row)
        evidence = unique_evidence
        grouped = {}
        for row in sorted(evidence, key=lambda item: (type(
                item.get("evidence_sequence")) is int,
                item.get("evidence_sequence") if type(item.get("evidence_sequence")) is int
                else -1)):
            descriptor = row.get("descriptor")
            key = (row.get("behaviour"), row.get("class_id") or tuple(descriptor or ()), row.get("outcome"),
                row.get("target_id"))
            if key not in grouped:
                grouped[key] = {**row, "count": 0,
                    "target_descriptor": dict(zip(("colour", "shape", "size"),
                        descriptor or (None, None, None))),
                    "action_ids": [], "source_observation_ids": [],
                    "representative_action_id": None,
                    "representative_source_observation_id": None}
            grouped[key]["count"] += 1
            grouped[key].update({name: value for name, value in row.items()
                if name not in {"count", "action_ids", "source_observation_ids",
                    "target_descriptor", "_parent_execution"}})
            grouped[key]["representative_action_id"] = row.get("action_id")
            grouped[key]["representative_source_observation_id"] = row.get(
                "source_observation_id")
            if row.get("action_id") and row["action_id"] not in grouped[key]["action_ids"]:
                grouped[key]["action_ids"].append(row["action_id"])
            if (row.get("source_observation_id") and row["source_observation_id"] not in
                    grouped[key]["source_observation_ids"]):
                grouped[key]["source_observation_ids"].append(row["source_observation_id"])
        significant = [row for row in evidence if row.get("outcome") in {
            "collected", "achievement_confirmed", "interaction_completed",
            "gameplay_failure_confirmed", "blocked_movement", "target_lost",
            "execution_failed", "execution_unavailable", "recovery_started",
            "recovery_replanned", "movement_unreliable", "movement_away",
            "no_progress"}]
        outcomes = (list(grouped.values()) if outcome_cursor is not None else
            list(grouped.values())[-12:])
        significant_keys = list(dict.fromkeys(
            (row.get("behaviour"), row.get("class_id") or tuple(row.get("descriptor") or ()),
                row.get("outcome"), row.get("target_id"))
            for row in significant[-4:]))
        selected_keys = set()
        for row in outcomes:
            key = (row.get("behaviour"), row.get("class_id") or tuple(row.get("descriptor") or ()),
                row.get("outcome"), row.get("target_id"))
            selected_keys.add(key)
            if key in significant_keys:
                row["recent"] = True
        outcomes.extend({**grouped[key], "recent": True}
            for key in significant_keys if key in grouped and key not in selected_keys)
        if mode in {"astar", "frontier"}:
            recovery_action_ids = list(dict.fromkeys(row.get("action_id") for row in evidence
                if row.get("action_id") and row.get("outcome") in {
                    "blocked_movement", "movement_away", "no_progress"}))[-4:]
            outcomes.append({"behaviour": "navigation", "outcome": f"{mode}_recovery_active",
                "target_descriptor": None, "count": 1, "recent": True,
                "navigation_mode": mode, "action_ids": recovery_action_ids,
                "route_available": route_available,
                "repeated_blocked_transitions": repeated_blocked})
        return {
            "behaviour_outcomes": outcomes,
            "execution_attempts": list(getattr(policy, "_strategic_executions", ()))[-12:],
            "stagnation": getattr(policy, "_strategic_stagnation", None),
            "policy_feedback": (policy._last_measurements or {}).get("policy_feedback"),
            "policy_stages": [{"id": row["id"], "state": row["state"],
                "attempts": row["attempts"], "outcome": policy.behaviour.action_outcomes.get(
                    row.get("last_action_id"))}
                for row in getattr(policy.behaviour, "behaviour_sequence_state", ())],
            "current_matches": matches,
            "player_located": player is not None,
            "player_localization_rejection": getattr(policy.behaviour, "localization_rejection", None),
            "player_location_source": policy.behaviour.localization_source,
            "player_localization_confidence": (player.confidence if player else 0.0),
            "player_position_normalized": [round(value / size, 3) for value, size in
                zip(player.point, policy.behaviour.viewport)] if player else None,
            "selected_target": selected_target,
            "navigation": {"mode": mode, "route_available": route_available,
                "repeated_blocked_transitions": repeated_blocked,
                "recovery_active": mode in {"astar", "frontier"},
                "selected_target_failure_count": selected_failures},
            "object_update_rejections": copy.deepcopy(getattr(policy,
                "_v9_rejections", [])),
            "source_observation_id": source_observation_id,
            "source_timestamp_s": source_timestamp_s,
            "previous_measurement_source": {
                "observation_id": (policy._last_measurements or {}).get(
                    "source_observation_id"),
                "timestamp_s": (policy._last_measurements or {}).get(
                    "measurement_source_timestamp_s")},
            "measurements": policy._last_measurements,
            "outcome_cursor_end": outcome_cursor_end,
        }

    @staticmethod
    def _prepare_frames(entries, *, max_images, candidates=(), source_observation_id=None,
                        timing=None):
        """Prepare selected screenshots off-thread, preserving chronological order."""
        from .strategic_images import prepare_strategic_screenshot

        frame_timings = {}
        selection_started_at = time.perf_counter()
        ordered = Strategy._select_representative_frames(entries, max_images=max_images)
        frame_timings["screenshot_selection_ms"] = (time.perf_counter() -
            selection_started_at) * 1000.0
        prepared = []
        image_started_at = time.perf_counter()
        with TemporaryDirectory(prefix="gca-v9-images-") as directory:
            root = Path(directory)
            for index, entry in enumerate(ordered):
                _timestamp, identifier, source = entry[:3]
                context_id = entry[3] if len(entry) > 3 else None
                cached = entry[4] if len(entry) > 4 else None
                if isinstance(cached, (bytes, bytearray, memoryview)):
                    prepared.append((identifier, bytes(cached), context_id))
                    continue
                if isinstance(source, (bytes, bytearray)):
                    path = root / f"source-{index}.img"
                    path.write_bytes(bytes(source))
                else:
                    path = Path(source)
                if candidates and identifier == source_observation_id:
                    from PIL import Image
                    from .visual_annotation import annotate_candidates
                    annotated_path = root / f"annotated-{index}.png"
                    with Image.open(path) as image:
                        annotate_candidates(image, candidates).save(annotated_path)
                    path = annotated_path
                image_path = prepare_strategic_screenshot(path, root)
                prepared.append((identifier, image_path.read_bytes(), context_id))
        frame_timings["screenshot_processing_ms"] = (time.perf_counter() -
            image_started_at) * 1000.0
        if timing is not None:
            timing.update(frame_timings)
        return prepared

    @staticmethod
    def _select_representative_frames(entries, *, max_images):
        """Keep the newest screenshot plus earlier observations with visible changes."""
        import cv2
        import numpy as np

        ordered = sorted(entries, key=lambda row: float(row[0]))
        limit = max(1, int(max_images))
        if len(ordered) <= limit:
            return ordered

        thumbnails = []
        for entry in ordered:
            _timestamp, _identifier, source = entry[:3]
            cached = entry[4] if len(entry) > 4 else None
            source = cached if isinstance(cached, (bytes, bytearray, memoryview)) else source
            raw = bytes(source) if isinstance(source, (bytes, bytearray, memoryview)) else Path(source).read_bytes()
            image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_GRAYSCALE)
            thumbnails.append(cv2.resize(image, (32, 32), interpolation=cv2.INTER_AREA)
                if image is not None else None)
        changes = [0.0]
        for index in range(1, len(ordered)):
            left, right = thumbnails[index - 1:index + 1]
            changes.append(float(np.mean(cv2.absdiff(left, right))) if left is not None and
                right is not None else 0.0)
        selected = [len(ordered) - 1]
        remaining = set(range(len(ordered) - 1))
        while remaining and len(selected) < limit:
            def rank(index):
                visual_distance = max((float(np.mean(cv2.absdiff(thumbnails[index],
                    thumbnails[other]))) for other in selected
                    if thumbnails[index] is not None and thumbnails[other] is not None),
                    default=0.0)
                temporal_distance = min(abs(index - other) for other in selected) / max(1, len(ordered))
                return changes[index] + .2 * visual_distance + .05 * temporal_distance
            chosen = max(remaining, key=rank)
            selected.append(chosen)
            remaining.remove(chosen)
        return [ordered[index] for index in sorted(selected)]

    @staticmethod
    def _fit_text_budget(system_prompt, prompt, *, tokenizer=None, model="gca-v8",
                         context_messages=(), diagnostics=None):
        """Fit every textual request message to the 3,000-token budget."""
        count_input = Strategy._input_token_counter(model, tokenizer)

        def count(value):
            return count_input(system_prompt, value, context_messages)

        fitted = str(prompt)
        total = count(fitted)
        is_v9 = fitted.startswith(prompt_v9.USER.partition("{current_strategy}")[0])
        if is_v9:
            before = total
            if total > TEXT_INPUT_TOKEN_BUDGET:
                if count("") > TEXT_INPUT_TOKEN_BUDGET:
                    raise ValueError("stable system and context text exceed the 3000-token budget")
                fitted, total = Strategy._fit_v9_text_budget(fitted, count)
            if diagnostics is not None:
                diagnostics.update(tokens_before=before, tokens_after=total, sections={})
                for name, original, retained in zip(
                        ("strategy", "measurements", "execution_feedback", "memory"),
                        prompt.split("\n\n", 4), fitted.split("\n\n", 4)):
                    original_tokens, retained_tokens = (
                        count_input("", json.dumps(json.loads(section.split("\n", 1)[1]),
                            ensure_ascii=False, separators=(",", ":")), ())
                        for section in (original, retained))
                    diagnostics["sections"][name] = {
                        "tokens_before": original_tokens, "tokens_after": retained_tokens,
                        "tokens_removed": max(0, original_tokens - retained_tokens)}
                    if name == "memory":
                        diagnostics["sections"][name].update(
                            notes_before=len(json.loads(original.split("\n", 1)[1])),
                            notes_after=len(json.loads(retained.split("\n", 1)[1])))
            return fitted, total
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total
        if count("") > TEXT_INPUT_TOKEN_BUDGET:
            raise ValueError("stable system and context text exceed the 3000-token budget")

        def section_bounds(value, heading):
            start = value.find(heading)
            if start < 0:
                return None
            body_start = value.find("\n", start)
            if body_start < 0:
                return None
            body_start += 1
            ends = [position for position in (value.find("\n\n", body_start),)
                    if position >= 0]
            end = ends[0] if ends else len(value)
            return body_start, end

        def replace_section(value, heading, replacement):
            bounds = section_bounds(value, heading)
            if bounds is None:
                return value
            start, end = bounds
            return value[:start] + replacement + value[end:]

        def transform_json_section(value, heading, transform):
            bounds = section_bounds(value, heading)
            if bounds is None:
                return value
            start, end = bounds
            try:
                data = json.loads(value[start:end].strip())
            except (TypeError, ValueError):
                return value
            compacted = json.dumps(transform(data), ensure_ascii=False, separators=(",", ":"))
            return value[:start] + compacted + value[end:]

        # Keep current measurements and indicator definitions while dropping older
        # measurements and duplicate outcomes from the serialized structured sections.
        fitted = transform_json_section(fitted,
            "Objective indicators and latest measurements:", lambda data: {
                **data, "indicators": data.get("indicators", [])[-8:],
                "values": data.get("values", [])[-8:]})
        fitted = transform_json_section(fitted, "Execution and gameplay feedback:",
            lambda data: {**data, "behaviour_outcomes": (
                [row for row in data.get("behaviour_outcomes", []) if row.get("recent")][-4:] +
                [row for row in data.get("behaviour_outcomes", []) if not row.get("recent")][-6:])})
        total = count(fitted)
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total

        fitted = replace_section(fitted, "Relevant memory:", '{"knowledge":[]}')
        total = count(fitted)
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total

        fitted = transform_json_section(fitted, "Execution and gameplay feedback:",
            lambda data: {**data, "behaviour_outcomes": (
                [row for row in data.get("behaviour_outcomes", []) if row.get("recent")][-3:] +
                [row for row in data.get("behaviour_outcomes", []) if not row.get("recent")][-3:])})
        total = count(fitted)
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total

        # Older prompts include rules in the user message.
        bounds = section_bounds(fitted, "Rules:")
        if bounds is not None:
            start, end = bounds
            rules = fitted[start:end].strip()
            allowance = max(120, min(len(rules),
                int(len(rules) * TEXT_INPUT_TOKEN_BUDGET / max(total, 1) * .8)))
            if len(rules) > allowance:
                head = int(allowance * .7)
                rules = rules[:head] + "\n[rule details compacted]\n" + rules[-(allowance-head):]
                fitted = fitted[:start] + rules + fitted[end:]
                total = count(fitted)

        if total > TEXT_INPUT_TOKEN_BUDGET:
            # Oversized retained strategies and feedback must not disable
            # inference. Keep the current plan and validated controls while
            # trimming historical and optional structured detail.
            def compact_strategy(data):
                return {
                    **{key: data.get(key) for key in ("player", "controls", "gameplay_plan")
                        if key in data},
                    **({"objects": data.get("objects", ())[:12]}
                        if isinstance(data.get("objects"), list) else {}),
                    **({"guidance": [{key: row.get(key) for key in
                        ("behaviour", "target", "priority", "action_name") if key in row}
                        for row in data.get("guidance", ())[:4] if isinstance(row, Mapping)]}
                        if isinstance(data.get("guidance"), list) else {}),
                    **({"behaviour_sequence": data.get("behaviour_sequence", ())[:1]}
                        if isinstance(data.get("behaviour_sequence"), list) else {})}
            fitted = transform_json_section(fitted, "Current strategy:", compact_strategy)
            fitted = transform_json_section(fitted, "Execution and gameplay feedback:",
                lambda data: {key: data.get(key) for key in ("selected_target",
                    "navigation", "recovery_status", "recent_significant_events")
                    if key in data})
            fitted = transform_json_section(fitted, "Visual candidates:", lambda data:
                data[:4] if isinstance(data, list) else data)
            fitted = transform_json_section(fitted,
                "Objective indicators and latest measurements:", lambda data: {
                    key: data.get(key) for key in ("score", "indicators", "values")
                    if key in data})
            total = count(fitted)
        if total > TEXT_INPUT_TOKEN_BUDGET:
            for heading, replacement in (
                    ("Visual candidates:", "[]"), ("Relevant memory:", '{"knowledge":[]}'),
                    ("Memory:", "[]"), ("Execution and gameplay feedback:", "{}")):
                fitted = replace_section(fitted, heading, replacement)
                total = count(fitted)
                if total <= TEXT_INPUT_TOKEN_BUDGET:
                    break
        if total > TEXT_INPUT_TOKEN_BUDGET:
            raise ValueError("dynamic request text exceeds the 3000-token budget after compaction")
        return fitted, total

    @staticmethod
    def _fit_v9_text_budget(prompt, count):
        # The V9 template puts each compact JSON value on its own line.
        strategy, measurements, feedback, memory = (
            json.loads(section.split("\n", 1)[1]) for section in prompt.split("\n\n", 4)[:4])

        def render(current_strategy, execution_feedback, retained_memory):
            return prompt_v9.USER.format(**{
                key: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
                for key, value in {"current_strategy": current_strategy,
                    "measurements": measurements, "gameplay_feedback": execution_feedback,
                    "memory": retained_memory}.items()})

        objects = strategy["objects"]
        sequence = strategy.get("behaviour_sequence", ())

        def stage_dependencies(stages):
            references = [reference for stage in stages
                for reference in (stage, *(condition for field in
                    ("start_conditions", "success_conditions", "interrupt_conditions")
                    for condition in stage.get(field, ())))]
            identifiers = {reference["class_id"] for reference in references
                if reference.get("class_id")}
            targets = [reference["target"] for reference in references
                if not reference.get("class_id") and reference.get("target")]
            return {row["id"] for row in objects if row["id"] in identifiers or
                any(all(row.get(field) == value for field, value in target.items())
                    for target in targets)}

        stage_classes = stage_dependencies(sequence)
        selected_class = feedback.get("selected_target", {}).get("class_id")
        required_classes = stage_classes | ({selected_class} if any(
            row["id"] == selected_class for row in objects) else set())
        class_feedback = feedback.get("object_classes", [])
        actionable_classes = {row["class_id"] for row in class_feedback if row["actionable_count"]}
        recent_classes = {row.get("class_id") for row in feedback.get("behaviour_outcomes", ())
            if row.get("recent")}

        def class_rank(row):
            class_id = row["id"]
            return (class_id in stage_classes, class_id == selected_class,
                class_id in recent_classes, class_id in actionable_classes,
                row.get("priority") or 0)

        ranked_objects = sorted(objects, key=class_rank, reverse=True)

        # The serializer omits instance IDs. Merge identical visible outcome
        # categories across instances while keeping distinct failure reasons.
        grouped_outcomes = {}
        for row in feedback.get("behaviour_outcomes", ()):
            key = tuple(row.get(field) for field in
                ("class_id", "behaviour", "outcome", "movement_status"))
            previous = grouped_outcomes.pop(key, None)
            if previous is not None:
                row = {**row, "count": previous.get("count", 1) + row.get("count", 1)}
                if previous.get("recent"):
                    row["recent"] = True
            grouped_outcomes[key] = row
        outcomes = sorted(reversed(grouped_outcomes.values()), key=lambda row: (
            bool(row.get("recent")), row.get("class_id") == selected_class and selected_class is not None,
            row.get("class_id") in stage_classes), reverse=True)
        consolidated_feedback = dict(feedback)
        if outcomes:
            consolidated_feedback["behaviour_outcomes"] = list(grouped_outcomes.values())
        policy_feedback = dict(feedback.get("policy_feedback", {}))
        if "new_failures" in policy_feedback:
            policy_feedback["new_failures"] = list(dict.fromkeys(policy_feedback["new_failures"]))
            consolidated_feedback["policy_feedback"] = policy_feedback
        fitted = render(strategy, consolidated_feedback, memory)
        total = count(fitted)
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total

        current_feedback = {key: feedback[key] for key in (
            "player", "selected_target", "policy_stages", "navigation_failures",
            "localization_failures", "stagnation") if key in feedback}
        if feedback.get("execution_attempts"):
            current_feedback["execution_attempts"] = feedback["execution_attempts"][:1]
        if feedback.get("object_update_rejections"):
            current_feedback["object_update_rejections"] = feedback["object_update_rejections"][-1:]
        policy_summary = {key: policy_feedback[key] for key in
            ("score_change", "score_causality", "indicator_changes", "source_observation_id", "source_timestamp_s",
             "objective_outcomes") if key in policy_feedback}
        # Keep the stable messages, measurements, and policy verbatim in
        # substance while reducing older or lower-priority evidence in passes.
        for classes, history, notes, positions in (
                (32, 16, 48, 3), (20, 10, 48, 1), (12, 6, 48, 0),
                (8, 4, 48, 0), (4, 3, 48, 0), (1, 1, 48, 0), (0, 1, 48, 0),
                (0, 0, 48, 0), (0, 0, 16, 0), (0, 0, 8, 0), (0, 0, 3, 0)):
            retained_ids = required_classes | {
                row["id"] for row in ranked_objects[:max(classes, len(stage_classes))]}
            compact_strategy = {**strategy, "objects": [
                row for row in objects if row["id"] in retained_ids]}
            compact_feedback = dict(current_feedback)
            if classes:
                compact_feedback["object_classes"] = [
                    {**row, "actionable_positions": row["actionable_positions"][:positions]}
                    for row in class_feedback if row["class_id"] in retained_ids]
            if outcomes:
                compact_feedback["behaviour_outcomes"] = outcomes[:max(1, history)]
            if history:
                for field in ("incomplete_object_definitions", "object_update_rejections"):
                    if feedback.get(field):
                        compact_feedback[field] = feedback[field][-history:]
            if policy_feedback.get("new_failures"):
                policy_summary["new_failures"] = policy_feedback["new_failures"][-max(1, history):]
            if policy_summary:
                compact_feedback["policy_feedback"] = policy_summary
            fitted = render(compact_strategy, compact_feedback, memory[-notes:] if notes else [])
            total = count(fitted)
            if total <= TEXT_INPUT_TOKEN_BUDGET:
                return fitted, total

        # Reserve space for evidence alongside the current stage and its classes.
        stage_status = {row["id"]: row["state"] for row in feedback.get("policy_stages", ())}
        current = next((index for index, stage in enumerate(sequence)
            if stage_status.get(stage["id"]) in {"pending", "running", "awaiting_verification"}), 0)
        active_id = sequence[current]["id"] if sequence else None
        essential_feedback = {key: value for key, value in current_feedback.items()
            if key != "policy_stages"}
        if active_id in stage_status:
            essential_feedback["policy_stages"] = [row for row in feedback["policy_stages"]
                if row["id"] == active_id]
        if outcomes:
            essential_feedback["behaviour_outcomes"] = outcomes[:1]
        if policy_feedback.get("new_failures"):
            essential_feedback["policy_feedback"] = {"new_failures": policy_feedback["new_failures"][-1:]}
        elif policy_summary:
            essential_feedback["policy_feedback"] = policy_summary
        memory_excerpt = memory[-1:]
        if memory_excerpt and len(memory_excerpt[0]) > 160:
            memory_excerpt = [memory_excerpt[0][:157].rsplit(" ", 1)[0] + "..."]

        def render_excerpt(stages, dependencies, stage_summary, evidence, notes):
            excerpt = {**strategy,
                "objects": [row for row in objects if row["id"] in dependencies]}
            if sequence:
                excerpt.update(behaviour_sequence=stages,
                    omitted_stage_count=len(sequence) - len(stages))
            if stage_summary:
                excerpt["stage_conditions_omitted"] = True
            fitted = render(excerpt, evidence, notes)
            total = count(fitted)
            action_registry = (excerpt.get("controls") or {}).get("actions") or []
            if total > TEXT_INPUT_TOKEN_BUDGET and action_registry:
                required = {stage.get("action_name") or stage["behaviour"] for stage in stages}
                required.update(row.get("action_name") for row in excerpt["objects"])
                bindings = [row for row in action_registry if row["name"] in required]
                if len(bindings) != len(action_registry):
                    excerpt["controls"] = {**excerpt["controls"], "actions": bindings}
                    excerpt["omitted_action_count"] = len(action_registry) - len(bindings)
                    fitted = render(excerpt, evidence, notes)
                    total = count(fitted)
            return fitted, total

        for size in range(len(sequence), 0, -1):
            start = min(current, len(sequence) - size)
            stages = sequence[start:start + size]
            fitted, total = render_excerpt(stages, stage_dependencies(stages), False,
                essential_feedback, memory_excerpt)
            if total <= TEXT_INPUT_TOKEN_BUDGET:
                return fitted, total

        # A single valid stage can contain 24 conditions. In tight budgets
        # retain its identity, action and class definitions as an excerpt.
        stages = sequence[current:current + 1]
        dependencies = stage_dependencies(stages)
        reduced_stages = [{key: value for key, value in stage.items()
            if key not in {"start_conditions", "success_conditions", "interrupt_conditions"}}
            for stage in stages]
        stage_options = [(False, stages, dependencies)]
        if reduced_stages != stages:
            stage_options.append((True, reduced_stages, dependencies))
            direct_dependencies = stage_dependencies(reduced_stages)
            if direct_dependencies != dependencies:
                stage_options.append((True, reduced_stages, direct_dependencies))
        paired = {key: essential_feedback[key] for key in
            ("execution_attempts", "object_update_rejections") if key in essential_feedback}
        single_signals = [{key: essential_feedback[key]} for key in (
            "object_update_rejections", "stagnation", "execution_attempts", "behaviour_outcomes", "policy_stages",
            "policy_feedback", "selected_target",
            "navigation_failures", "localization_failures", "player") if key in essential_feedback]
        evidence_options = [essential_feedback, paired, *single_signals]
        for notes in (memory_excerpt, []):
            for evidence in evidence_options:
                for stage_summary, visible, required in stage_options:
                    fitted, total = render_excerpt(visible, required, stage_summary, evidence, notes)
                    if total <= TEXT_INPUT_TOKEN_BUDGET:
                        return fitted, total
        for notes in (memory_excerpt, []):
            for stage_summary, visible, required in stage_options:
                fitted, total = render_excerpt(visible, required, stage_summary, {}, notes)
                if total <= TEXT_INPUT_TOKEN_BUDGET:
                    return fitted, total
        raise ValueError("dynamic V9 request text exceeds the 3000-token budget after compaction")

    @staticmethod
    def _build_bootstrap_message(snapshot):
        controls = {"public_descriptions": str(snapshot.get("notes") or ""),
            "allowed_keys": snapshot.get("controls", {}).get("allowed_keys", []),
            "mouse_buttons": snapshot.get("controls", {}).get("mouse_buttons", [])}
        return prompt_v9.EPISODE_BOOTSTRAP.format(
            game_name=snapshot["game_name"], game_rules=snapshot["game_rules"],
            available_controls=json.dumps(controls, ensure_ascii=False,
                separators=(",", ":")))

    @staticmethod
    def _fit_bootstrap_message(system_prompt, bootstrap, *, model, token_budget=None):
        """Fit required stable context to the full text budget before dynamic compaction."""
        count = Strategy._input_token_counter(model)
        # The dynamic prompt fitter accounts for this message alongside the
        # system prompt and compacts only the remaining sections. A separate
        # 1,800-token ceiling rejected valid game rules and controls before
        # that total-budget compaction could run.
        stable_budget = min(TEXT_INPUT_TOKEN_BUDGET,
            int(token_budget) if token_budget is not None else TEXT_INPUT_TOKEN_BUDGET)
        if count(system_prompt, bootstrap) <= stable_budget:
            return bootstrap
        start = bootstrap.find("Rules:\n")
        end = bootstrap.find("\n\nControls:", start)
        if start < 0 or end < 0:
            return bootstrap
        heading_end = start + len("Rules:")
        if bootstrap[heading_end:heading_end + 2] == "\r\n":
            body_start = heading_end + 2
        elif bootstrap[heading_end:heading_end + 1] == "\n":
            body_start = heading_end + 1
        else:
            return bootstrap
        rules = bootstrap[body_start:end]
        fixed = bootstrap[:body_start] + "{}" + bootstrap[end:]
        if count(system_prompt, fixed) > stable_budget:
            raise ValueError("stable episode bootstrap exceeds its prompt token allocation")
        low, high = 0, len(rules)
        best = fixed
        while low <= high:
            keep = (low + high) // 2
            if keep >= len(rules):
                candidate_rules = rules
            elif keep <= 0:
                candidate_rules = "[game rules compacted]"
            else:
                head = (keep + 1) // 2
                tail = keep // 2
                candidate_rules = (rules[:head] + "\n[game rules compacted]\n" +
                    (rules[-tail:] if tail else ""))
            candidate = bootstrap[:body_start] + candidate_rules + bootstrap[end:]
            if count(system_prompt, candidate) <= stable_budget:
                best = candidate
                low = keep + 1
            else:
                high = keep - 1
        return best

    @staticmethod
    def _bootstrap_compacted_rules_token_count(system_prompt, bootstrap, *, model):
        count = Strategy._input_token_counter(model)
        start = bootstrap.find("Rules:\n")
        end = bootstrap.find("\n\nControls:", start)
        if start < 0 or end < 0:
            return count(system_prompt, bootstrap)
        body_start = start + len("Rules:\n")
        compacted = bootstrap[:body_start] + "[game rules compacted]" + bootstrap[end:]
        return count(system_prompt, compacted)

    @staticmethod
    def _snapshot(policy, observation, outcome_cursor=None, *,
            source_observation_id=None, source_timestamp_s=None):
        snapshot_started_at = time.perf_counter()
        game = policy._context.game
        notes = getattr(getattr(getattr(game, "player", None), "context", None),
            "control_notes", "")
        keys, buttons = policy.strategy_controls()
        guidance = copy.deepcopy(policy.behaviour.strategy or {})
        player = policy.behaviour.player
        feedback_started_at = time.perf_counter()
        feedback_policy = getattr(policy, "_sampled_feedback_policy", policy)
        feedback = Strategy._gameplay_feedback(feedback_policy, outcome_cursor=outcome_cursor,
            source_observation_id=(source_observation_id or
                str(getattr(observation, "observation_id", "") or "") or None),
            source_timestamp_s=(source_timestamp_s if source_timestamp_s is not None
                else float(observation.t)))
        feedback["object_update_rejections"] = copy.deepcopy(getattr(policy, "_v9_rejections", ()))
        if (guidance.get("behaviour_sequence") !=
                (feedback_policy.behaviour.strategy or {}).get("behaviour_sequence")):
            feedback.pop("policy_stages", None)
        feedback_assembly_ms = (time.perf_counter() - feedback_started_at) * 1000.0
        outcome_cursor_end = feedback.pop("outcome_cursor_end", outcome_cursor or 0)
        measurements = copy.deepcopy(policy._last_measurements or {})
        controls = {"bindings": guidance.get("controls"),
            "allowed_keys": sorted(keys), "mouse_buttons": sorted(buttons)}
        memory = {"retained_findings": guidance.get("strategic_findings", ""),
            "persistent_guidance": guidance.get("guidance", []),
            "persistent_semantic": getattr(policy, "_persistent_memory", ""),
            "episode": copy.deepcopy(getattr(policy, "_episode_memory", []))}
        memory["retrieval_context"] = " ".join((str(notes or ""),
            str(guidance.get("gameplay_policy") or ""), str(policy._gameplay_plan or "")))
        from .episode_memory import confirmed_lesson_entry_ids
        memory["verified_ids"] = confirmed_lesson_entry_ids(memory["episode"],
            getattr(policy, "_confirmed_lesson_provenance", ())) | {
                row["id"] for row in memory["episode"] if row["category"] == "FAILURES"
                and row["content"] == getattr(policy, "_verified_failure_lessons", {}).get(row["id"])}
        snapshot = {
            "game_name": (getattr(game, "game_name", None) or getattr(game, "name", None) or
                getattr(game, "game_id", None) or "unknown"),
            "game_rules": str(getattr(game, "game_rules", "") or
                getattr(game, "description", "") or ""),
            "notes": str(notes or ""), "guidance": guidance, "feedback": feedback,
            "measurements": measurements, "controls": controls, "memory": memory,
            "gameplay_plan": str(policy._gameplay_plan or "(no plan yet)"),
            "objective_indicators": copy.deepcopy(policy._objective_indicators),
            "max_words": int(policy._strategic_max_words),
            "model": getattr(policy.client, "model", "gca-v8"),
            "v9_objects": copy.deepcopy(getattr(policy, "_v9_objects", {})),
            "_outcome_cursor_end": outcome_cursor_end,
        }
        snapshot["_preparation_timings_ms"] = {
            "snapshot_build_ms": (time.perf_counter() - snapshot_started_at) * 1000.0,
            "feedback_assembly_ms": feedback_assembly_ms}
        return snapshot

    @staticmethod
    def _freeze_snapshot_policy(policy):
        """Copy the mutable policy fields needed by snapshot assembly once."""
        from types import SimpleNamespace

        behavior = policy.behaviour
        feedback_started_at = time.perf_counter()
        frozen_behavior = SimpleNamespace(
            strategy=copy.deepcopy(getattr(behavior, "strategy", None)),
            visible=tuple((kind, descriptor, tuple(objects), priority)
                for kind, descriptor, objects, priority in getattr(behavior, "visible", ())),
            player=getattr(behavior, "player", None),
            viewport=tuple(getattr(behavior, "viewport", (0, 0))),
            localization_source=getattr(behavior, "localization_source", None),
            localization_rejection=getattr(behavior, "localization_rejection", None),
            perception_counts=copy.deepcopy(getattr(behavior, "perception_counts", {})),
            selected_target=copy.deepcopy(getattr(behavior, "selected_target", None)),
            navigation_plan=copy.deepcopy(getattr(behavior, "navigation_plan", {})),
            target_failures=copy.deepcopy(getattr(behavior, "target_failures", {})),
            evidence=tuple(getattr(behavior, "evidence", ())),
            blocked_transition_history=copy.deepcopy(getattr(
                behavior, "blocked_transition_history", ())),
            behaviour_sequence_state=copy.deepcopy(getattr(behavior, "behaviour_sequence_state", ())),
            action_outcomes=copy.deepcopy(getattr(behavior, "action_outcomes", {})),
            _effective_priority=lambda _descriptor, priority: priority)
        feedback_copy_ms = (time.perf_counter() - feedback_started_at) * 1000.0

        copy_started_at = time.perf_counter()
        context = getattr(policy, "_context", None)
        game = getattr(context, "game", None) or SimpleNamespace()
        game_player = getattr(game, "player", None)
        player_context = getattr(game_player, "context", None)
        control_reader = getattr(policy, "strategy_controls", None)
        keys, buttons = control_reader() if callable(control_reader) else (set(), set())
        frozen_game = SimpleNamespace(
            game_name=getattr(game, "game_name", None),
            name=getattr(game, "name", None), game_id=getattr(game, "game_id", None),
            game_rules=getattr(game, "game_rules", ""),
            description=getattr(game, "description", ""),
            player=SimpleNamespace(context=SimpleNamespace(
                control_notes=str(getattr(player_context, "control_notes", "") or ""))))
        frozen = SimpleNamespace(
            _context=SimpleNamespace(game=frozen_game), behaviour=frozen_behavior,
            _last_measurements=copy.deepcopy(getattr(policy, "_last_measurements", None)),
            _strategic_executions=copy.deepcopy(list(getattr(policy, "_strategic_executions", ()))[-12:]),
            _strategic_stagnation=copy.deepcopy(getattr(policy, "_strategic_stagnation", None)),
            _gameplay_plan=str(getattr(policy, "_gameplay_plan", "") or ""),
            _objective_indicators=copy.deepcopy(getattr(policy, "_objective_indicators", [])),
            _persistent_memory=copy.deepcopy(getattr(policy, "_persistent_memory", "")),
            _episode_memory=([] if getattr(policy, "_learning_ablation", None) in {"E04", "E05"}
                else copy.deepcopy(getattr(policy, "_episode_memory", []))),
            _v9_objects=copy.deepcopy(getattr(policy, "_v9_objects", {})),
            _v9_rejections=copy.deepcopy(getattr(policy, "_v9_rejections", ())),
            _confirmed_lesson_provenance=copy.deepcopy(
                getattr(policy, "_confirmed_lesson_provenance", ())),
            _verified_failure_lessons=dict(getattr(policy, "_verified_failure_lessons", {})),
            _game_info={key: getattr(policy, "_game_info", {}).get(key)
                for key in ("controls", "description")},
            _initial_discrete_movement=getattr(policy, "_initial_discrete_movement", False),
            explorer=SimpleNamespace(_input_semantics=dict(
                getattr(getattr(policy, "explorer", None), "_input_semantics", {}) or {})),
            _strategic_max_words=int(getattr(policy, "_strategic_max_words", 300)),
            client=SimpleNamespace(model=getattr(getattr(policy, "client", None), "model", "gca-v8")),
            strategy_controls=lambda: (set(keys), set(buttons)))
        return frozen, feedback_copy_ms, (time.perf_counter() - copy_started_at) * 1000.0

    @staticmethod
    def _build_prompt(snapshot):
        compact = lambda value: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        guidance, measurements = snapshot["guidance"], snapshot["measurements"]
        controls = snapshot["controls"]
        guidance_rows = {}
        for row in guidance.get("guidance", []):
            identity = (row.get("class_id"), row.get("behaviour"), compact(row.get("target")))
            current = guidance_rows.get(identity)
            if current is None or row.get("priority", 0) > current.get("priority", 0):
                guidance_rows[identity] = row
        current_strategy = {"player": guidance.get("player"),
            "controls": guidance.get("controls"),
            "gameplay_plan": snapshot["gameplay_plan"],
            "guidance": list(guidance_rows.values()),
            "behaviour_sequence": guidance.get("behaviour_sequence", [])}
        measurements = {"score": measurements.get("score"),
            "indicators": snapshot["objective_indicators"],
            "requested_indicator_names": [row.get("name") for row in
                snapshot["objective_indicators"] if isinstance(row, dict) and
                isinstance(row.get("name"), str)],
            "values": measurements.get("indicator_values", []),
            "timestamps": measurements.get("indicator_timestamps", {})}
        controls["public_descriptions"] = snapshot["notes"]
        memory = Strategy._compact_memory(snapshot["memory"])
        prompt_module = prompt_v8 if snapshot.get("prompt_variant", "v9") == "v8" else prompt_v9
        if prompt_module is prompt_v9:
            objects = list(snapshot.get("v9_objects", {}).values())
            current_strategy = prompt_v9.serialize_strategy(
                guidance.get("player"), snapshot.get("v9_objects", {}))
            if snapshot.get("lifecycle_recovery"):
                current_strategy["lifecycle_recovery"] = snapshot["lifecycle_recovery"]
            current_strategy.update({key: guidance[key] for key in
                ("controls", "gameplay_policy", "behaviour_sequence") if guidance.get(key)})
            if snapshot.get("objective_indicators"):
                current_strategy["objective_indicators"] = [
                    {"name": row["name"], **row.get("reward_semantics", {}),
                        **{key: row[key] for key in ("purpose", "semantic_status") if key in row}}
                    for row in snapshot["objective_indicators"] if isinstance(row, dict)]
            measurements = prompt_v9.serialize_measurements(
                snapshot.get("measurements"), snapshot.get("objective_indicators", ()))
            gameplay_feedback = prompt_v9.serialize_execution_feedback(snapshot.get("feedback"))
            memory = prompt_v9.serialize_memory(snapshot.get("memory"), objects)
        else:
            gameplay_feedback = snapshot["feedback"]
        dynamic_values = {
            "current_strategy": compact(current_strategy),
            "measurements": compact(measurements),
            "gameplay_feedback": compact(gameplay_feedback),
            "memory": compact(memory)}
        if prompt_module is prompt_v8:
            dynamic_values.update(game_name=snapshot["game_name"],
                game_rules=snapshot["game_rules"], available_controls=compact(controls))
        return prompt_module.USER.format(**dynamic_values)

    @staticmethod
    def _normalize_v9_response(policy, response, candidates=()):
        """Turn the compact strategic update into native CPU strategy state."""
        current = policy.behaviour.strategy or {}
        controls = copy.deepcopy(current.get("controls") or {
            "movement": [], "motion": "discrete" if
                getattr(policy, "_initial_discrete_movement", False) else "continuous",
            "aim": "none", "attack": {"key": None, "mouse_button": None},
            "interact": {"key": None, "mouse_button": None},
            "shoot": {"key": None, "mouse_button": None}, "actions": []})
        controls.update(copy.deepcopy(response.get("controls", {})))
        keys, buttons = policy.strategy_controls()
        info = getattr(policy, "_game_info", {})
        notes = str(info.get("controls") or "")
        control_rules = notes + " " + str(info.get("description") or "")
        controls["movement"] = movement_bindings(keys, control_rules, controls["movement"])
        semantics = getattr(getattr(policy, "explorer", None), "_input_semantics", {})
        modes = {semantics.get(row["key"]) for row in controls["movement"]}
        if getattr(policy, "_initial_discrete_movement", False) or "discrete" in modes:
            controls["motion"] = "discrete"
        elif "continuous" in modes:
            controls["motion"] = "continuous"
        sequence = copy.deepcopy(response.get("behaviour_sequence",
            current.get("behaviour_sequence", [])))
        named = {row["name"]: row for row in controls.get("actions", ())}
        for field in ("attack", "interact", "shoot"):
            named.setdefault(field, controls[field])
        rejections = list(response.get("_object_rejections", ()))
        player = copy.deepcopy(current.get("player") or
            {"mode": "unknown", "identity": None, "anchor": None})
        if response.get("player"):
            identity = {key: response["player"].get(key)
                for key in ("colour", "shape", "size")}
            if identity.get("colour") is not None:
                player = {"mode": "visual", "identity": identity, "anchor": None}
        objects = copy.deepcopy(getattr(policy, "_v9_objects", {}))
        aliases = {}

        response_objects = tuple(response.get("objects", ()))
        # Apply removals first so replacing a class at capacity is independent
        # of the ordering of rows in the strategic response.
        for row in response_objects:
            if row.get("remove") is not True:
                continue
            identifier = row["id"]
            objects.pop(identifier, None)

        for row in response_objects:
            identifier = row["id"]
            if row.get("remove") is True:
                continue
            previous = objects.get(identifier)
            if previous is None and len(objects) >= 48:
                rejections.append({"class_id": row["id"],
                    "attributes": list(row), "reason": "object class capacity 48 exceeded"})
                continue
            update = {**(previous or {}), **row, "id": identifier}
            if previous and "behaviour" in row and row["behaviour"] != previous.get("behaviour"):
                update["effect"] = copy.deepcopy(row.get("effect", {}))
            elif previous and isinstance(previous.get("effect"), dict) and isinstance(
                    row.get("effect"), dict):
                update["effect"] = {**previous["effect"], **row["effect"]}
            required = ("colour", "shape", "size", "behaviour", "priority")
            if any(key not in update for key in required):
                rejections.append({"class_id": row["id"],
                    "attributes": [key for key in required if key not in update],
                    "reason": "merged class definition is incomplete"})
                continue
            valid_behaviours = {"approach", "collect", "avoid", "attack", "interact"}
            if (update["behaviour"] not in valid_behaviours or any(
                    not prompt_v9._matches(update[key], prompt_v9.TARGET_PROPERTIES[key])
                    for key in ("colour", "shape", "size"))):
                rejections.append({"class_id": row["id"],
                    "attributes": ["colour", "shape", "size", "behaviour"],
                    "reason": "merged class definition contains invalid attributes"})
                continue
            if not (0 <= update["priority"] <= 1):
                rejections.append({"class_id": row["id"], "attributes": ["priority"],
                    "reason": "merged class priority is invalid"})
                continue
            resource = str(update.get("resource_indicator") or "").strip().casefold()
            if resource:
                update["resource_indicator"] = resource
            elif "critical_threshold" in update or "resource_indicator" in update:
                rejections.append({"field": "objects", "class_id": identifier,
                    "attributes": ["resource_indicator", "critical_threshold"],
                    "reason": "resource threshold requires a named indicator"})
                for field in ("resource_indicator", "critical_threshold"):
                    if previous and field in previous:
                        update[field] = previous[field]
                    else:
                        update.pop(field, None)
            objects[identifier] = update

        if (player.get("mode") in {"unknown", "visual"} and
                not (player.get("identity") or {}).get("colour")):
            def semantic_name(value):
                return " ".join(re.findall(r"[a-z0-9]+", str(value).casefold()))

            moved_names = []
            for sentence in re.split(r"[.!?;\n]+", notes):
                moved = re.search(r"\bmove\s+(?:the\s+)?"
                    r"([a-z0-9][a-z0-9_-]*(?:\s+[a-z0-9][a-z0-9_-]*){0,2})",
                    sentence, re.I)
                if moved:
                    moved_names.append(semantic_name(moved.group(1)))
            matched_ids = set()
            for name in moved_names:
                for identifier in objects:
                    if semantic_name(identifier) == name:
                        matched_ids.add(identifier)
                for alias, target in aliases.items():
                    if semantic_name(alias) == name and target in objects:
                        matched_ids.add(target)
            if len(matched_ids) == 1:
                object_definition = objects[next(iter(matched_ids))]
                identity = {key: object_definition.get(key)
                    for key in ("colour", "shape", "size")}
                current_identity = player.get("identity") or {}
                if all(identity.values()) and identity != {
                        key: current_identity.get(key) for key in identity}:
                    player = {"mode": "visual", "identity": identity, "anchor": None}
        prior_actions = {row["name"]: row
            for row in (current.get("controls") or {}).get("actions", ())}
        prior_stages = {row["id"]: row for row in current.get("behaviour_sequence", ())}
        required_actions = {row.get("action_name") for row in
            (*sequence, *prior_stages.values(), *objects.values())}

        def binding_is_available(binding):
            key, button = binding.get("key"), binding.get("mouse_button")
            return bool((key or button) and (key is None or key in keys)
                and (button is None or button in buttons))

        explicit_actions = controls.get("actions", [])
        present = {row["name"] for row in explicit_actions}
        # Keep omitted bindings referenced by a retained or replacement stage.
        # An explicit empty sequence and empty actions list can clear both.
        if "behaviour_sequence" in response and not sequence:
            required_actions = {row.get("action_name") for row in objects.values()}
        explicit_actions.extend(copy.deepcopy(row) for name, row in prior_actions.items()
            if name in required_actions and name not in present and binding_is_available(row))
        if len(explicit_actions) > 12:
            stage_actions = {row.get("action_name") or row["behaviour"]
                for row in (*sequence, *prior_stages.values())}
            retained_names = {row["name"] for row in sorted(explicit_actions, key=lambda row: (
                row["name"] not in stage_actions, row["name"] not in required_actions))[:12]}
            for row in explicit_actions:
                if row["name"] not in retained_names:
                    rejections.append({"field": "controls.actions", "action_name": row["name"],
                        "reason": "action registry capacity exceeded"})
            explicit_actions = [row for row in explicit_actions if row["name"] in retained_names]
        controls["actions"] = explicit_actions
        named.update((row["name"], row) for row in explicit_actions)
        available_actions = sorted(name for name, row in named.items() if binding_is_available(row))
        available_classes = sorted(name for name, row in objects.items() if row.get("colour"))
        for rejection in rejections:
            field = rejection.get("field", "")
            if field.startswith("controls"):
                rejection.update(available_keys=sorted(keys), available_mouse_buttons=sorted(buttons),
                    available_actions=available_actions)
            elif field == "behaviour_sequence":
                rejection.update(available_actions=available_actions, available_classes=available_classes)

        def resolve_stage(stage):
            stage = copy.deepcopy(stage)
            references = [stage, *(condition for field in ("start_conditions",
                "success_conditions", "interrupt_conditions") for condition in stage.get(field, ()))]
            for reference in references:
                class_id = reference.get("class_id")
                if not class_id:
                    continue
                definition = objects.get(class_id)
                if definition is None or not definition.get("colour"):
                    return None, f"unknown stage class {class_id}"
                reference["target"] = {field: definition.get(field)
                    for field in ("colour", "shape", "size")}
            action_name = stage.get("action_name")
            if action_name is None and not stage.get("target") and stage["behaviour"] != "wait":
                action_name = stage["behaviour"]
            if action_name:
                binding = named.get(action_name, {})
                if not binding_is_available(binding):
                    return None, f"unavailable stage action {action_name}"
                if binding.get("mouse_button") and not (stage.get("target") or {}).get("colour"):
                    return None, f"mouse stage action {action_name} requires a visual target"
            if stage.get("target") and not stage["target"].get("colour"):
                return None, "stage target requires a detectable colour"
            return stage, None

        valid_sequence = []
        for proposed in sequence:
            stage, reason = resolve_stage(proposed)
            if reason:
                rejections.append({"field": "behaviour_sequence", "stage_id": proposed["id"],
                    "reason": reason, "available_actions": available_actions,
                    "available_classes": available_classes})
                if proposed["id"] in prior_stages:
                    stage, _ = resolve_stage(prior_stages[proposed["id"]])
            if stage is not None:
                valid_sequence.append(stage)
        for identifier, definition in objects.items():
            action = definition.get("action_name")
            if action and action not in available_actions:
                rejections.append({"field": "objects", "class_id": identifier,
                    "attributes": ["action_name"], "reason": f"unavailable object action {action}",
                    "available_actions": available_actions})
                previous_action = getattr(policy, "_v9_objects", {}).get(identifier, {}).get("action_name")
                if previous_action in available_actions:
                    definition["action_name"] = previous_action
                else:
                    definition.pop("action_name", None)
        guidance = []
        outcome_associations = []
        resource_associations = []
        measurements = response.get("measurements", {})
        indicators = _v9_indicator_definitions(response.get("objective_indicators", ()),
            control_rules, rejections)
        registered = {row["name"].casefold(): row for row in merge_objective_indicators(
            getattr(policy, "_objective_indicators", []) or [], indicators)}
        for row in objects.values():
            if row.get("behaviour") in {"approach", "collect", "avoid", "attack", "interact"}:
                target = {key: row.get(key) for key in ("colour", "shape", "size")}
                if target["colour"] is not None:
                    guidance.append({"behaviour": row["behaviour"], "target": target, "class_id": row["id"],
                        "priority": row.get("priority", .5)})
                    if row.get("action_name"):
                        guidance[-1]["action_name"] = row["action_name"]
                    if row.get("resource_indicator"):
                        resource_associations.append({"target": target, "class_id": row["id"],
                            "resource_indicator": row["resource_indicator"],
                            "critical_threshold": row.get("critical_threshold")})
                    effects = row.get("effect", {})
                    for indicator, expected_change in effects.items():
                        definition = registered.get(indicator.strip().casefold(), {})
                        if (definition.get("semantic_status") == "uncertain" or
                                definition.get("purpose") == "survival_resource"
                                and expected_change == "decrease"):
                            rejections.append({"field": "objects.effect", "class_id": row["id"],
                                "attributes": [indicator],
                                "reason": "indicator change cannot verify achievement with current semantics"})
                            continue
                        outcome_associations.append({"behaviour": row["behaviour"],
                            "target": target, "class_id": row["id"], "indicators": [indicator],
                            "expected_change": expected_change})
        score = measurements.get("score")
        indicator_values = [{"name": key, "value": value, "max_value": None}
            for key, value in measurements.items() if key != "score" and
            (type(value) in {int, float} or value is None)]
        memory_updates = []
        known = {row.get("content") for row in getattr(policy, "_episode_memory", ())
            if isinstance(row, dict)}
        for index, note in enumerate(response.get("memory", ())):
            if note not in known:
                import hashlib
                entry_id = hashlib.sha256(note.encode("utf-8")).hexdigest()[:20]
                memory_updates.append({"op": "ADD", "id": f"v9-{entry_id}",
                    "category": "MECHANICS", "content": note})
                known.add(note)
        return {"player": player, "controls": controls, "guidance": guidance,
            "resource_associations": resource_associations,
            "shoot": bool(current.get("shoot", False)),
            "gameplay_policy": response.get("gameplay_policy", current.get("gameplay_policy", "")),
            "gameplay_plan": str(getattr(policy, "_gameplay_plan", "") or ""),
            "strategic_findings": "", "score": score,
            "objective_indicators": indicators,
            "indicator_values": indicator_values, "gameplay_failures": [
                row["description"] for row in response.get("gameplay_failures", ())
                if row.get("observed") is True],
            "outcome_associations": outcome_associations, "behaviour_sequence": valid_sequence,
            "memory_updates": memory_updates, "semantic_objects": [],
            "_v9_objects": objects, "_v9_object_aliases": aliases,
            "_object_rejections": rejections}

    @staticmethod
    def _compact_memory(memory):
        if not isinstance(memory, dict):
            return {}
        retained, seen = [], set()
        for section in ("retained_findings", "persistent_guidance", "persistent_semantic", "episode"):
            value = memory.get(section)
            rows = value if isinstance(value, list) else [value]
            for row in rows:
                if row in (None, "", [], {}):
                    continue
                key = json.dumps(row, ensure_ascii=False, sort_keys=True, default=str)
                if key not in seen:
                    retained.append(row)
                    seen.add(key)
        return {"knowledge": retained[-48:]}

    @staticmethod
    def _reconcile_lesson_provenance(provenance, before, after, operation):
        """Bind verification to unchanged lesson content across memory operations."""
        before_by_id = {row["id"]: row for row in before}
        after_by_id = {row["id"]: row for row in after}
        op = operation.get("op")
        directly_updated = (operation.get("entry_id") if op == "UPDATE" else None)
        removed_ids = ({operation.get("entry_id")} if op == "REMOVE" else
            set(operation.get("entry_ids", ())) if op == "MERGE" else set())
        merged_id = operation.get("id") if op == "MERGE" else None
        reconciled = []
        for row in provenance:
            entry_id = row.get("entry_id")
            expected = row.get("verified_content")
            entry = after_by_id.get(entry_id)
            if entry is None and entry_id not in before_by_id and entry_id not in removed_ids:
                # The verified ADD may be later in this same response's operation
                # batch. Keep its provenance until that operation is applied.
                reconciled.append(row)
                continue
            if (not entry or entry["category"] != "TECHNIQUES" or
                    not isinstance(expected, str) or entry_id in removed_ids or
                    entry_id == merged_id):
                continue
            if entry_id == directly_updated and (
                    ("content" in operation and operation["content"] != expected) or
                    ("category" in operation and operation["category"] != "TECHNIQUES")):
                continue
            updated = dict(row)
            if entry["content"] != expected:
                # A compaction may shorten an untouched entry. Retain its evidence,
                # but bind it to the exact surviving content.
                updated["verified_content"] = entry["content"]
            reconciled.append(updated)
        return reconciled

    @staticmethod
    def _prepare_request(snapshot, entries, max_images):
        timings = snapshot.setdefault("_preparation_timings_ms", {})
        prompt_module = prompt_v8 if snapshot.get("prompt_variant", "v9") == "v8" else prompt_v9
        prompt_started_at = time.perf_counter()
        system_prompt = prompt_module.SYSTEM.format(max_words=snapshot["max_words"])
        prompt = Strategy._build_prompt(snapshot)
        bootstrap = ""
        context_messages = ()
        if prompt_module is prompt_v9:
            bootstrap = Strategy._fit_bootstrap_message(system_prompt,
                Strategy._build_bootstrap_message(snapshot), model=snapshot["model"])
            context_messages = ({"role": "user", "content": bootstrap},)
        diagnostics = {}
        try:
            prompt, input_tokens = Strategy._fit_text_budget(system_prompt, prompt,
                model=snapshot["model"], context_messages=context_messages,
                diagnostics=diagnostics)
        except ValueError as error:
            if (not bootstrap or not any(reason in str(error) for reason in (
                        "dynamic V9 request text exceeds", "stable system and context text exceed"))):
                raise
            fixed_tokens = Strategy._bootstrap_compacted_rules_token_count(
                system_prompt, bootstrap, model=snapshot["model"])
            # Preserve every control and the bootstrap framing, but shorten the
            # rules only when their unabridged form leaves too little room for
            # the dynamic strategy and feedback to fit the shared text budget.
            fallback_budget = max(min(1800, TEXT_INPUT_TOKEN_BUDGET - 1), fixed_tokens)
            if fallback_budget >= TEXT_INPUT_TOKEN_BUDGET:
                raise
            bootstrap = Strategy._fit_bootstrap_message(system_prompt, bootstrap,
                model=snapshot["model"], token_budget=fallback_budget)
            context_messages = ({"role": "user", "content": bootstrap},)
            diagnostics = {}
            prompt, input_tokens = Strategy._fit_text_budget(system_prompt, prompt,
                model=snapshot["model"], context_messages=context_messages,
                diagnostics=diagnostics)
        if diagnostics:
            snapshot["_prompt_compaction"] = diagnostics
            feedback = json.loads(prompt.split("\n\n", 4)[2].split("\n", 1)[1])
            snapshot["_prepared_stagnation_id"] = (feedback.get("stagnation") or {}).get("evidence_id")
            snapshot["_prepared_policy_rejections"] = len(feedback.get("object_update_rejections", ()))
        timings["prompt_construction_ms"] = (time.perf_counter() -
            prompt_started_at) * 1000.0
        frame_timings = {}
        images = Strategy._prepare_frames(entries, max_images=max_images,
            candidates=(),
            source_observation_id=snapshot.get("source_observation_id"),
            timing=frame_timings)
        timings.update(frame_timings)
        return system_prompt, prompt, images, input_tokens, (), bootstrap

    async def _prepare_snapshot_and_request(self, client, frozen_policy, observation,
            entries, *, max_images, request_id, elapsed_s, source, policy,
            outcome_cursor, source_observation_id, feedback_copy_ms,
            snapshot_capture_ms):
        snapshot_started_at = time.perf_counter()
        snapshot = await asyncio.to_thread(self._snapshot, frozen_policy, observation,
            outcome_cursor=outcome_cursor,
            source_observation_id=source_observation_id,
            source_timestamp_s=source["source_timestamp_s"])
        snapshot["prompt_variant"] = self.prompt_variant
        if source.get("request_phase") == "recovery":
            snapshot["lifecycle_recovery"] = source["lifecycle_recovery"]
            if self._recovery_advice:
                snapshot["lifecycle_recovery"] = {**snapshot["lifecycle_recovery"],
                    "previous_model_observation": self._recovery_advice}
            snapshot["feedback"] = {"behaviour_outcomes": []}
            snapshot["measurements"] = {}
        feedback_count = len(snapshot["feedback"]["behaviour_outcomes"])
        source["feedback_count"] = feedback_count
        source["outcome_cursor_end"] = snapshot.get("_outcome_cursor_end", outcome_cursor)
        snapshot_timings = snapshot.pop("_preparation_timings_ms", {})
        policy._emit_debug_event("gcav4.strategic_preparation_timing", {
            "stage": "snapshot_assembly", "request_id": request_id,
            "source_observation_id": source_observation_id,
            "feedback_copy_ms": round(feedback_copy_ms, 3),
            "other_snapshot_capture_ms": round(max(0.0,
                snapshot_capture_ms - feedback_copy_ms), 3),
            "snapshot_worker_ms": round((time.perf_counter() -
                snapshot_started_at) * 1000.0, 3),
            **{key: round(float(value), 3) for key, value in snapshot_timings.items()}})
        def request_sending(metadata):
            phase = source.get("request_phase", "gameplay")
            if not self._request_context_valid(source["score_generation"], policy, phase):
                lifecycle = self.latest_lifecycle_snapshot
                reason = ("no_readable_observation" if lifecycle is None else
                    "lifecycle_context_changed" if source["score_generation"] != policy._score_context_generation
                    else "lifecycle_phase_changed")
                raise _StrategicRequestDeferred(reason + "_before_submission")
            evidence_id = source.get("reassessment_evidence_id")
            if evidence_id:
                if evidence_id != policy._strategic_reassessment_pending:
                    raise _StrategicRequestDeferred("stagnation_evidence_superseded_before_submission")
                if evidence_id == metadata.get("prepared_stagnation_id"):
                    policy._strategic_reassessment_pending = None
                else:
                    metadata.pop("reassessment_evidence_id", None)
                    metadata["reassessment_deferred_reason"] = "stagnation_omitted_by_prompt_budget"
            metadata["request_sent"] = True
            measurement_started = getattr(policy.behaviour, "strategic_measurement_started", None)
            if phase == "gameplay" and callable(measurement_started):
                measurement_started(request_id, source["source_timestamp_s"],
                    policy._strategic_inference_timeout_s)
            policy._emit_debug_event("model.request.created", {**metadata, "state": "started"})

        prepared = await self._prepare_and_request(client, snapshot, entries,
            max_images=max_images, request_id=request_id, elapsed_s=elapsed_s,
            source_observation_id=source_observation_id, request_metadata=source,
            on_prepared=request_sending,
            on_timing=lambda payload: policy._emit_debug_event(
                "gcav4.strategic_preparation_timing", {
                    **payload, "request_id": request_id,
                    "source_observation_id": source_observation_id}))

        (reply, latency), *metadata = prepared
        if (source.get("request_phase") != "recovery" and
                isinstance(reply, Mapping) and "parsed" in reply):
            try:
                def prepare_update():
                    validated = self._validate_response(frozen_policy, reply["parsed"])
                    if self.prompt_variant == "v9":
                        return {"_normalized_update": self._normalize_v9_response(
                            frozen_policy, validated)}
                    return {"_validated_update": validated}

                reply = {**reply, **await asyncio.to_thread(prepare_update)}
            except (ValueError, TypeError, KeyError) as error:
                reply = {**reply, "_validation_error": str(error)}
        return ((reply, latency), *metadata)

    def _validate_response(self, policy, parsed, *, stale=False):
        options = {"max_words": policy._strategic_max_words}
        if self.prompt_variant == "v9":
            options.update(previous_player=None if stale else
                (policy.behaviour.strategy or {}).get("player"),
                existing_objects={} if stale else getattr(policy, "_v9_objects", {}),
                objective_indicators=() if stale else getattr(policy, "_objective_indicators", ()))
        controls = policy.strategy_controls()
        try:
            return self.prompt_module.validate(parsed, *controls, **options)
        except ValueError:
            if self.prompt_variant != "v9" or not isinstance(parsed, dict):
                raise
            optional_policy = ("controls", "behaviour_sequence", "gameplay_policy")
            if not any(field in parsed for field in optional_policy):
                raise
        retained = {key: value for key, value in parsed.items() if key not in optional_policy}
        validated = self.prompt_module.validate(retained, *controls, **options)
        rejections = []
        for field in optional_policy:
            if field not in parsed:
                continue
            candidate = {**retained, field: parsed[field]}
            try:
                validated = self.prompt_module.validate(candidate, *controls, **options)
            except ValueError as error:
                value = parsed[field]
                partial = None
                if field == "controls" and isinstance(value, dict):
                    partial = {}
                    for key, setting in value.items():
                        if key == "actions" and isinstance(setting, list):
                            actions = []
                            for action in setting[:12]:
                                try:
                                    self.prompt_module.validate({**retained, "controls": {
                                        **partial, "actions": [*actions, action]}}, *controls, **options)
                                except ValueError as action_error:
                                    rejections.append({"field": "controls.actions",
                                        "action_name": action.get("name") if isinstance(action, dict) else None,
                                        "reason": str(action_error)})
                                else:
                                    actions.append(action)
                            if actions or not setting:
                                partial["actions"] = actions
                        else:
                            try:
                                self.prompt_module.validate({**retained,
                                    "controls": {**partial, key: setting}}, *controls, **options)
                            except ValueError as control_error:
                                rejections.append({"field": f"controls.{key}", "reason": str(control_error)})
                            else:
                                partial[key] = setting
                elif field == "behaviour_sequence" and isinstance(value, list):
                    partial = []
                    for stage in value[:12]:
                        try:
                            self.prompt_module.validate({**retained,
                                field: [*partial, stage]}, *controls, **options)
                        except ValueError as stage_error:
                            rejections.append({"field": field,
                                "stage_id": stage.get("id") if isinstance(stage, dict) else None,
                                "reason": str(stage_error)})
                            previous = None if stale or not isinstance(stage, dict) else next((
                                row for row in (policy.behaviour.strategy or {}).get("behaviour_sequence", ())
                                if row["id"] == stage.get("id")
                                and not any(accepted["id"] == row["id"] for accepted in partial)), None)
                            if previous is not None:
                                partial.append(previous)
                        else:
                            partial.append(stage)
                rejections.append({"field": field, "reason": str(error)})
                if partial:
                    retained[field] = partial
                    validated = self.prompt_module.validate(retained, *controls, **options)
            else:
                retained = candidate
        validated.setdefault("_object_rejections", []).extend(rejections)
        return validated

    @staticmethod
    def _input_token_counter(model="gca-v8", tokenizer=None):
        from agents.context_management import ContextManager

        model = str(model)
        if tokenizer is None and model.casefold().startswith("gpt-"):
            try:
                import tiktoken
                try:
                    tokenizer = tiktoken.encoding_for_model(model)
                except KeyError:
                    tokenizer = tiktoken.get_encoding("o200k_base")
            except (ImportError, ValueError):
                tokenizer = None
        elif tokenizer is None:
            tokenizer = model
        manager = ContextManager(model=model, context_capacity=TEXT_INPUT_TOKEN_BUDGET,
            fallback_capacity=TEXT_INPUT_TOKEN_BUDGET, tokenizer=tokenizer)

        def count(system_prompt, prompt, context_messages=()):
            messages = [{"role": "system", "content": str(system_prompt)}]
            messages.extend({"role": row["role"], "content": row["content"]}
                for row in context_messages if isinstance(row, Mapping) and
                    row.get("role") in {"user", "assistant"} and
                    isinstance(row.get("content"), str))
            messages.append({"role": "user", "content": str(prompt)})
            return manager.estimate({"messages": messages}).total_input_tokens
        return count

    @staticmethod
    def _count_input_tokens(system_prompt, prompt, *, model="gca-v8"):
        return Strategy._input_token_counter(model)(system_prompt, prompt)

    async def _prepare_and_request(self, client, snapshot, entries, *, max_images,
                                   request_id, elapsed_s, source_observation_id=None,
                                   request_metadata=None, on_prepared=None,
                                   on_timing=None):
        snapshot = {**snapshot, "source_observation_id": source_observation_id}
        prepared = await asyncio.to_thread(self._prepare_request, snapshot, entries,
            max_images)
        if len(prepared) == 6:
            system_prompt, prompt, prepared_images, input_tokens, candidates, bootstrap = prepared
        else:  # Compatibility for tests and callers overriding request preparation.
            system_prompt, prompt, prepared_images, input_tokens, candidates = prepared
            bootstrap = ""
        candidate_metadata = copy.deepcopy(list(candidates))
        prepared_observation_ids = [row[0] for row in prepared_images]
        for row in prepared_images:
            identifier, image_bytes = row[:2]
            self._prepared_frame_cache[str(identifier)] = bytes(image_bytes)
        while len(self._prepared_frame_cache) > self.frames.maxlen:
            self._prepared_frame_cache.pop(next(iter(self._prepared_frame_cache)))
        if not prepared_images:
            raise ValueError("strategic request has no valid screenshot")
        if request_metadata is not None:
            request_metadata["image_index"] = [
                {"observation_id": row[0],
                    "context_id": row[2] if len(row) > 2 else None}
                for row in prepared_images]
            request_metadata["screenshot_observation_ids"] = prepared_observation_ids
            request_metadata["prepared_prompt_text_tokens"] = input_tokens
            if "_prompt_compaction" in snapshot:
                request_metadata["prompt_compaction"] = snapshot["_prompt_compaction"]
            if snapshot.get("_prepared_stagnation_id"):
                request_metadata["prepared_stagnation_id"] = snapshot["_prepared_stagnation_id"]
            if snapshot.get("_prepared_policy_rejections"):
                request_metadata["prepared_policy_rejections"] = snapshot["_prepared_policy_rejections"]
        if on_timing is not None:
            on_timing({"stage": "asynchronous_screenshot_prompt_preparation",
                **{key: round(float(value), 3) for key, value in
                    snapshot.get("_preparation_timings_ms", {}).items()}})
        reply, latency = await self._request(client, prompt,
            tuple(row[1] for row in prepared_images), system_prompt=system_prompt,
            max_words=snapshot["max_words"],
            request_id=request_id,
            observation_ids=tuple(prepared_observation_ids),
            elapsed_s=elapsed_s, visual_candidates=candidate_metadata,
            prompt_variant=snapshot.get("prompt_variant", "v9"),
            text_context_messages=([{"role": "user", "content": bootstrap}]
                if bootstrap else None), on_timing=on_timing,
            before_send=(lambda: on_prepared(request_metadata)) if on_prepared else None,
            objective_indicators=snapshot.get("objective_indicators", ()))
        return ((reply, latency), input_tokens,
            tuple(row[0] for row in prepared_images), candidate_metadata)

    async def _request(self, client, prompt, frames, *, system_prompt=None, max_words,
                       request_id=None, observation_ids=(), elapsed_s=None,
                       visual_candidates=(), prompt_variant="v9",
                       text_context_messages=None, on_timing=None,
                       objective_indicators=(), before_send=None):
        prompt_module = prompt_v8 if str(prompt_variant).casefold() == "v8" else prompt_v9
        system_prompt = system_prompt or prompt_module.SYSTEM.format(max_words=max_words)
        with TemporaryDirectory(prefix="gca-v9-") as directory:
            payload_started_at = time.perf_counter()
            paths, prompt_record = await asyncio.to_thread(
                Strategy._write_request_payload, directory, tuple(frames),
                system_prompt, prompt, text_context_messages)
            if on_timing is not None:
                on_timing({"stage": "provider_payload_preparation",
                    "duration_ms": round((time.perf_counter() -
                        payload_started_at) * 1000.0, 3)})
            if before_send is not None:
                before_send()
            writer = getattr(client, "debug_writer", None)
            started = time.monotonic()
            metadata = {"request_id": request_id,
                "episode_id": getattr(getattr(client, "context", None), "episode_id", None),
                "elapsed_s": elapsed_s, "request_started_monotonic": started,
                "request_type": f"strategic_{prompt_variant}",
                "prompt_variant": str(prompt_variant), "model": getattr(client, "model", None),
                "screenshot_observation_ids": list(observation_ids),
                "text_context_messages": copy.deepcopy(text_context_messages or []),
                "candidate_free_localization": prompt_variant == "v9"}
            debug_request_id = None
            debug_metadata = {**metadata, "request_started_monotonic": started,
                "attached_image_count": len(frames)}
            try:
                if writer is not None and hasattr(writer, "start_request"):
                    try:
                        debug_request_id = writer.start_request(prompt_record,
                            metadata=debug_metadata)
                    except Exception:
                        debug_request_id = None
                schema = (prompt_module.response_schema(max_words,
                    objective_indicators=objective_indicators)
                    if prompt_module is prompt_v9 else prompt_module.response_schema(max_words))
                reply, latency = await client.run_structured(prompt=prompt, image_paths=paths,
                    schema=schema, system_prompt=system_prompt,
                    text_context_messages=text_context_messages)
            except BaseException as error:
                if writer is not None:
                    incomplete = getattr(error, "finish_reason", None) is not None
                    failure_metadata = {**debug_metadata,
                        "response_arrived_monotonic": time.monotonic(),
                        "status": "incomplete" if incomplete else "failed",
                        "raw_text": getattr(error, "raw_text", None),
                        "finish_reason": getattr(error, "finish_reason", None),
                        "usage": getattr(error, "usage", None),
                        "latency_s": getattr(error, "latency_s", None),
                        "error": f"{type(error).__name__}: {error}"[:500]}
                    if isinstance(error, asyncio.CancelledError):
                        failure_metadata["status"] = "cancelled"
                    if debug_request_id and hasattr(writer, "update_request"):
                        try:
                            writer.update_request(debug_request_id, {
                                "raw_text": getattr(error, "raw_text", None),
                                "finish_reason": getattr(error, "finish_reason", None),
                                "usage": getattr(error, "usage", None),
                                "latency_s": getattr(error, "latency_s", None)},
                                metadata=failure_metadata)
                        except Exception:
                            pass
                    else:
                        try:
                            writer.submit(prompt_record, {
                                "raw_text": getattr(error, "raw_text", None),
                                "finish_reason": getattr(error, "finish_reason", None)},
                                metadata=failure_metadata)
                        except Exception:
                            pass
                raise
            if writer is not None:
                response_metadata = {**debug_metadata,
                    "response_arrived_monotonic": time.monotonic(),
                    "response_elapsed_s": (float(elapsed_s) + float(latency)
                        if isinstance(elapsed_s, (int, float)) else None),
                    "status": ("incomplete" if reply.get("finish_reason") == "length"
                        else "received"), "raw_text": reply.get("text"),
                    "finish_reason": reply.get("finish_reason"),
                    "parsed": reply.get("parsed"), "usage": reply.get("usage", {}),
                    "latency_s": latency}
                answer = {"raw_text": reply.get("text"),
                    "parsed": reply.get("parsed"), "finish_reason": reply.get("finish_reason"),
                    "usage": reply.get("usage", {}), "latency_s": latency}
                if debug_request_id and hasattr(writer, "update_request"):
                    try:
                        writer.update_request(debug_request_id, answer,
                            metadata=response_metadata)
                    except Exception:
                        pass
                else:
                    try:
                        writer.submit(prompt_record, answer, metadata=response_metadata)
                    except Exception:
                        pass
            return reply, latency

    @staticmethod
    def _write_request_payload(directory, frames, system_prompt, prompt,
                               text_context_messages):
        paths = []
        for index, frame in enumerate(frames):
            path = Path(directory) / f"{index}.jpg"
            path.write_bytes(frame)
            paths.append(path)
        prompt_record = {"system_prompt": system_prompt,
            "text_context_messages": copy.deepcopy(text_context_messages or []),
            "prompt": prompt,
            "images": [{"type": "image_url", "image_url": {
                "url": "data:image/jpeg;base64," + base64.b64encode(
                    bytes(frame)).decode("ascii")}} for frame in frames]}
        return paths, prompt_record

    def _capture_observation(self, policy, observation, *, active, recovery=None):
        generation = policy._score_context_generation
        if self.context_generation is not None and self.context_generation != generation:
            self.invalidate_context(generation)
        else:
            self.context_generation = generation
        observation_id = str(getattr(observation, "observation_id", "") or "")
        previous = self.latest_lifecycle_snapshot or {}
        self.latest_lifecycle_snapshot = {
            "observation_id": observation_id,
            "timestamp_s": float(observation.t),
            "active": bool(active),
            "lifecycle_state": getattr(policy, "_lifecycle_state",
                "active" if active else "inactive"),
            "score_generation": generation, "recovery": recovery}
        now = float(observation.t)
        frame = observation.image_bytes
        if frame is None and observation.screenshot_path:
            frame = observation.screenshot_path
        if frame is None:
            return
        observation_id = str(observation.observation_id or
            f"observation:{now:.9f}")
        sampled_now = (now - self.last_frame_at >= policy._strategic_screenshot_frequency_s
            or (active and previous.get("recovery") is not None))
        if not active:
            self._last_frame_active = False
        if (active or recovery is not None) and self.initial_wait_started_at is None:
            self.initial_wait_started_at = now
        if sampled_now:
            self.frames.append((now, observation_id, frame, generation, bool(active)))
            self.last_frame_at = now
            self._last_frame_active = bool(active)
            if self._context_refill_pending:
                self.next_at = max(self.next_at, now + policy._strategic_interval_s)
                self._context_refill_pending = False
        return now, generation, sampled_now

    def publish(self, policy, observation, *, active, recovery=None):
        """Publish source-bound state and schedule a separate strategic callback."""
        captured = self._capture_observation(policy, observation, active=active, recovery=recovery)
        recovering = bool(recovery and recovery.get("eligible"))
        if active:
            self._recovery_advice = None
        if not captured or not (active or recovering) or policy.client is None:
            self._publication = None
            self._cancel_schedule()
            return
        now, generation, sampled_now = captured
        if (getattr(policy, "_learning_ablation", None) == "E04" and
                self.last_applied_request_id is not None):
            self._publication = None
            self._cancel_schedule()
            return
        if sampled_now and self.frames[-1][1] != self._last_scheduled_observation_id:
            frozen, feedback_ms, other_ms = self._freeze_snapshot_policy(policy)
            self._publication = (policy, frozen, feedback_ms, other_ms, now, generation,
                self.frames[-1][1], recovery if recovering else None)
            self._cancel_schedule()
        if self._schedule_handle is None:
            self._arm_schedule(now)

    def suspend_publication(self, *, require_next_sample=False):
        """Suspend unsent requests until another valid active observation."""
        self.latest_lifecycle_snapshot = None
        self._last_frame_active = False
        self._publication = None
        self._cancel_schedule()
        if require_next_sample:
            self.last_frame_at = float("-inf")

    def _cancel_schedule(self):
        if self._schedule_handle is not None:
            self._schedule_handle.cancel()
            self._schedule_handle = None

    def _arm_schedule(self, now):
        if self._publication is None or self.inflight is not None:
            return
        policy, frozen, _, _, _, _, _, recovery = self._publication
        evidence = (frozen._strategic_stagnation or {}).get("evidence_id")
        reassessment = (recovery is None and evidence and
            evidence == policy._strategic_reassessment_pending and
            evidence != self._last_reassessment_attempt_id)
        due = max(now if reassessment else self.next_at,
            self.initial_wait_started_at + policy._strategic_initial_wait_s)
        self._schedule_handle = asyncio.get_running_loop().call_later(
            max(0., due - now), self._run_scheduled_request, max(now, due))

    def _run_scheduled_request(self, now):
        self._schedule_handle = None
        if self._publication is None:
            return
        policy, frozen, feedback_ms, other_ms, sampled_at, generation, source_id, recovery = self._publication
        self._publication = None
        phase = "recovery" if recovery is not None else "gameplay"
        if not self._request_context_valid(generation, policy, phase):
            return
        # A prior response may have changed the strategy since the frame was
        # sampled. Keep visual evidence at the sampled boundary and refresh
        # policy inputs so the next response merges into the current policy.
        live_strategy = policy.behaviour.strategy or {}
        sampled_policy = copy.copy(frozen)
        sampled_policy.behaviour = copy.copy(frozen.behaviour)
        sampled_evidence = (sampled_policy._strategic_stagnation or {}).get("evidence_id")
        live_evidence = (policy._strategic_stagnation or {}).get("evidence_id")
        if sampled_evidence != live_evidence:
            sampled_policy._strategic_stagnation = None
            frozen._strategic_stagnation = None
        frozen._sampled_feedback_policy = sampled_policy
        frozen.behaviour.strategy = copy.deepcopy(live_strategy)
        for field in ("_v9_objects", "_v9_rejections", "_objective_indicators",
                "_last_measurements", "_gameplay_plan"):
            setattr(frozen, field, copy.deepcopy(getattr(policy, field)))
        if getattr(policy, "_learning_ablation", None) not in {"E04", "E05"}:
            frozen._episode_memory = copy.deepcopy(policy._episode_memory)
            frozen._confirmed_lesson_provenance = copy.deepcopy(policy._confirmed_lesson_provenance)
            frozen._verified_failure_lessons = dict(policy._verified_failure_lessons)
        self._schedule_request(policy, now, generation, active=recovery is None, recovery=recovery,
            publication=(frozen, feedback_ms, other_ms),
            sampled_source=(sampled_at, source_id))

    def submit(self, policy, observation, *, active):
        """Direct scheduling compatibility for isolated harness callers."""
        captured = self._capture_observation(policy, observation, active=active)
        if captured:
            now, generation, _ = captured
            self._schedule_request(policy, now, generation, active=active)

    def _context_is_active(self, generation, policy):
        lifecycle = self.latest_lifecycle_snapshot
        return (lifecycle is not None and lifecycle["active"] and
            lifecycle["lifecycle_state"] == "active" and
            generation == lifecycle["score_generation"] == policy._score_context_generation)

    def _request_context_valid(self, generation, policy, phase):
        if phase == "gameplay":
            return self._context_is_active(generation, policy)
        lifecycle = self.latest_lifecycle_snapshot or {}
        recovery = lifecycle.get("recovery") or {}
        return (not lifecycle.get("active") and recovery.get("eligible") is True and
            generation == lifecycle.get("score_generation") == policy._score_context_generation)

    def _schedule_request(self, policy, now, generation, *, active, publication=None,
            sampled_source=None, recovery=None):
        phase = "recovery" if recovery is not None else "gameplay"
        evidence_id = ((publication[0]._strategic_stagnation or {}).get("evidence_id")
            if publication is not None and active else None)
        reassessment = evidence_id and evidence_id == policy._strategic_reassessment_pending
        early_reassessment = reassessment and evidence_id != self._last_reassessment_attempt_id
        if (not (active or recovery) or policy.client is None or
                not self._request_context_valid(generation, policy, phase)):
            return
        scheduling_eligible = (now >= self.initial_wait_started_at + max(
            0.0, float(policy._strategic_initial_wait_s)) and
            self.inflight is None and (now >= self.next_at or early_reassessment))
        if not scheduling_eligible:
            return
        interval = max(0.0, float(policy._strategic_interval_s))
        cutoff = self.next_at - interval if self.next_at > 0 else now - interval
        entries_by_id = {}
        for row in self.frames:
            context_id = row[3] if len(row) > 3 else generation
            if (float(row[0]) >= cutoff and context_id == generation and
                    (len(row) < 5 or row[4] == active) and
                    (sampled_source is None or row[0] <= sampled_source[0])):
                entries_by_id[row[1]] = (*row[:3], context_id,
                    self._prepared_frame_cache.get(str(row[1])))
        entries = list(entries_by_id.values())
        if sampled_source is not None:
            row = next((row for row in reversed(self.frames)
                if row[:2] == sampled_source and row[3] == generation and row[4] == active), None)
            if row is None:
                return
            entries = [entry for entry in entries if entry[0] < row[0]]
            entries.append((*row[:4], self._prepared_frame_cache.get(str(row[1]))))
        if not entries:
            return
        entries.sort(key=lambda row: float(row[0]))
        source_timestamp_s, source_observation_id, source_frame, source_generation = \
            entries[-1][:4]
        if publication is not None and source_observation_id == self._last_scheduled_observation_id:
            return
        if publication is not None:
            self._last_scheduled_observation_id = source_observation_id
        request_id = uuid4().hex
        snapshot_capture_started_at = time.perf_counter()
        frozen_policy, feedback_copy_ms, other_snapshot_capture_ms = \
            (publication or self._freeze_snapshot_policy(policy))
        snapshot_capture_ms = (time.perf_counter() - snapshot_capture_started_at) * 1000.0
        policy._emit_debug_event("gcav4.strategic_preparation_timing", {
            "stage": "synchronous_snapshot_capture", "request_id": request_id,
            "source_observation_id": source_observation_id,
            "feedback_copy_ms": round(feedback_copy_ms, 3),
            "other_snapshot_capture_ms": round(other_snapshot_capture_ms, 3),
            "synchronous_snapshot_capture_ms": round(snapshot_capture_ms, 3)})
        source = {"request_id": request_id,
            "request_type": f"strategic_{self.prompt_variant}",
            "prompt_variant": self.prompt_variant,
            "source_observation_id": source_observation_id,
            "model": getattr(policy, "strategic_model_id", None),
            "source_timestamp_s": source_timestamp_s,
            "started_at": time.monotonic(), "feedback_count": None,
            "outcome_cursor_start": self.outcome_cursor,
            "outcome_cursor_end": self.outcome_cursor,
            "image_index": [{"observation_id": row[1], "context_id": row[3]}
                for row in entries],
            "source_viewport": frozen_policy.behaviour.viewport,
            "score_generation": source_generation, "context_id": source_generation,
            "lifecycle_state": self.latest_lifecycle_snapshot["lifecycle_state"],
            "request_phase": phase,
            "deadline_before_request_s": self.next_at,
            "active_gameplay": bool(active)}
        if recovery is not None:
            source["lifecycle_recovery"] = recovery
        if reassessment:
            source["reassessment_evidence_id"] = evidence_id
            self._last_reassessment_attempt_id = evidence_id
        self.source = source
        self.source_frame = source_frame
        if interval > 0:
            deadline = self.next_at if self.next_at > 0 else now
            while deadline <= now:
                deadline += interval
            self.next_at = deadline
        else:
            self.next_at = now
        # Build feedback and the final prompt snapshot from copied state in a
        # worker. Scheduling state and single-flight ownership are established
        # synchronously above, so later observations cannot alter this request.
        from types import SimpleNamespace
        self.inflight = asyncio.create_task(self._prepare_snapshot_and_request(
            policy.client, frozen_policy, SimpleNamespace(t=now,
                observation_id=source_observation_id),
            tuple(entries), max_images=self.max_images, request_id=request_id,
            elapsed_s=now, source=source, policy=policy,
            outcome_cursor=self.outcome_cursor,
            source_observation_id=source_observation_id,
            feedback_copy_ms=feedback_copy_ms,
            snapshot_capture_ms=snapshot_capture_ms),
            name="gca-v9-strategy")

    @staticmethod
    def _valid_screenshot(frame):
        """Return whether a byte frame or local screenshot path decodes as an image."""
        try:
            import cv2
            import numpy as np
            if isinstance(frame, (bytes, bytearray, memoryview)):
                data = np.frombuffer(frame, np.uint8)
                return bool(data.size and cv2.imdecode(data, cv2.IMREAD_COLOR) is not None)
            path = Path(frame)
            return path.is_file() and path.stat().st_size > 0 and cv2.imread(
                str(path), cv2.IMREAD_COLOR) is not None
        except Exception:
            return False

    def invalidate_context(self, generation, *, preserve_deadline=False):
        """Invalidate frame history while allowing the single in-flight request to finish."""
        self._publication = None
        self._last_scheduled_observation_id = None
        self._cancel_schedule()
        if isinstance(self.source, dict):
            self.source["obsolete"] = True
            self.source["obsolete_reason"] = "lifecycle_context_changed"
        self.context_generation = generation
        self.frames.clear()
        self._prepared_frame_cache.clear()
        self.last_frame_at = float("-inf")
        self._last_frame_active = False
        self._context_refill_pending = not (preserve_deadline and self.prompt_variant == "v9")
        self.latest_lifecycle_snapshot = None
        self._recovery_advice = None

    def harvest(self, policy, observation):
        task = self.inflight
        if task is not None and task.done():
            source = self.source
            source_frame = self.source_frame
            self.inflight = self.source = None
            self.source_frame = None
        elif task is None and self._completed_obsolete:
            task, source, source_frame = self._completed_obsolete.popleft()
        else:
            return
        result = {"state": "failed", "model_response_received": False}
        next_v9_objects = None
        next_v9_aliases = None
        next_v9_rejections = None
        diagnostic_v9_objects = {}
        diagnostic_v9_aliases = {}
        diagnostic_v9_rejections = []
        try:
            task_result = task.result()
            if len(task_result) == 3:
                (reply, latency), input_tokens, image_ids = task_result
            else:
                (reply, latency), input_tokens, image_ids, _unused_candidates = task_result
            context_by_observation = {row.get("observation_id"): row.get("context_id")
                for row in source.get("image_index", ()) if isinstance(row, Mapping)}
            source["image_index"] = [{"observation_id": identifier,
                "context_id": context_by_observation.get(identifier)}
                for identifier in image_ids]
            result.update(model_response_received=True, latency_s=latency,
                usage=reply.get("usage"), prompt_text_tokens=input_tokens)
            if "screenshot_observation_ids" in source and (
                    tuple(source["screenshot_observation_ids"]) != tuple(image_ids) or
                    source["source_observation_id"] not in image_ids or
                    any(context_by_observation.get(identifier) != source["score_generation"]
                        for identifier in image_ids)):
                raise ValueError("strategic response source screenshots do not match request context")
            if source["request_id"] == self.last_applied_request_id:
                raise ValueError("duplicate V9 measurement response")
            if source.get("request_phase") == "recovery":
                parsed = reply.get("parsed")
                failures = parsed.get("gameplay_failures") if isinstance(parsed, Mapping) else None
                descriptions = [row["description"][:180] for row in failures[:4]
                    if isinstance(row, Mapping) and row.get("observed") is True
                    and isinstance(row.get("description"), str)] if isinstance(failures, list) else []
                if descriptions and self._request_context_valid(
                        source["score_generation"], policy, "recovery"):
                    self._recovery_advice = {"source_observation_id": source["source_observation_id"],
                        "visible_failures": descriptions}
                current = self._request_context_valid(source["score_generation"], policy, "recovery")
                event = {**source, **result, "state": "observed_recovery" if current else "obsolete",
                    "reason": ("recovery_screen_cannot_update_gameplay_policy" if current else
                        "recovery_context_changed_before_response"),
                    "response_observed_at_s": float(observation.t)}
                policy._emit_debug_event("model.response", event)
                policy._emit_debug_event("gca_v4.strategy", event)
                return
            stale_context = (source.get("obsolete") is True or
                source["score_generation"] != policy._score_context_generation)
            current_strategy = policy.behaviour.strategy or {}
            next_v9_objects = None
            next_v9_aliases = None
            next_v9_rejections = None
            if reply.get("_validation_error"):
                raise ValueError(reply["_validation_error"])
            accepted = (reply.get("_validated_update") if not stale_context else None)
            normalized = None if stale_context else reply.get("_normalized_update")
            if accepted is None and normalized is None:
                accepted = self._validate_response(policy, reply["parsed"], stale=stale_context)
            if self.prompt_variant == "v9":
                if stale_context:
                    # Normalize reusable guidance in isolation. The result may
                    # inform gameplay, but cannot rewrite current object classes.
                    normalize_policy = copy.copy(policy)
                    normalize_policy.behaviour = copy.copy(policy.behaviour)
                    normalize_policy.behaviour.strategy = None
                    normalize_policy._v9_objects = {}
                    normalize_policy._v9_object_aliases = {}
                    normalize_policy._objective_indicators = []
                    for field in ("controls", "gameplay_policy", "behaviour_sequence"):
                        accepted.pop(field, None)
                    accepted = self._normalize_v9_response(normalize_policy, accepted)
                    diagnostic_v9_objects = accepted.pop("_v9_objects", {})
                    diagnostic_v9_aliases = accepted.pop("_v9_object_aliases", {})
                    diagnostic_v9_rejections = accepted.pop("_object_rejections", [])
                else:
                    accepted = (normalized if normalized is not None else
                        self._normalize_v9_response(policy, accepted))
                    next_v9_objects = accepted.pop("_v9_objects")
                    next_v9_aliases = accepted.pop("_v9_object_aliases")
                    next_v9_rejections = accepted.pop("_object_rejections", [])
                    diagnostic_v9_objects = copy.deepcopy(next_v9_objects)
                    diagnostic_v9_aliases = copy.deepcopy(next_v9_aliases)
                    diagnostic_v9_rejections = copy.deepcopy(next_v9_rejections)
            if stale_context:
                # Retain reusable strategic guidance from a response that crossed
                # a confirmed restart, while dropping its frame-bound evidence.
                known_categories = {row.get("id"): row.get("category")
                    for row in getattr(policy, "_episode_memory", ())
                    if isinstance(row, dict)}
                accepted["memory_updates"] = [row for row in
                    accepted.get("memory_updates", ()) if isinstance(row, dict) and
                    row.get("op") not in {"REMOVE", "MERGE"} and
                    row.get("category", known_categories.get(
                        row.get("id", row.get("entry_id")))) != "SPATIAL"]
                accepted["semantic_objects"] = []
                if self.prompt_variant == "v9":
                    accepted["player"] = copy.deepcopy(
                        current_strategy.get("player") or
                        {"mode": "unknown", "identity": None, "anchor": None})
                accepted["guidance"] = self._merge_obsolete_guidance(
                    current_strategy.get("guidance", ()), accepted.get("guidance", ()),
                    current_objects=getattr(policy, "_v9_objects", {}),
                    current_aliases=getattr(policy, "_v9_object_aliases", {}),
                    obsolete_objects=diagnostic_v9_objects,
                    obsolete_aliases=diagnostic_v9_aliases)
                for key in ("controls", "resource_associations", "shoot",
                        "outcome_associations", "behaviour_sequence", "gameplay_policy"):
                    if key in current_strategy:
                        accepted[key] = copy.deepcopy(current_strategy[key])
                if self.prompt_variant == "v9":
                    accepted["behaviour_sequence"] = copy.deepcopy(
                        current_strategy.get("behaviour_sequence", []))
                    accepted["gameplay_policy"] = current_strategy.get("gameplay_policy", "")
                current_findings = str(current_strategy.get("strategic_findings") or "")
                obsolete_findings = str(accepted.get("strategic_findings") or "")
                accepted["strategic_findings"] = current_findings or obsolete_findings
                accepted["objective_indicators"] = []
                accepted["score"] = None
                accepted["indicator_values"] = []
                accepted["gameplay_failures"] = []
            object_limit = getattr(self.prompt_module, "OBJECT_CLASS_LIMIT", 48)
            if len(accepted["guidance"]) > object_limit:
                raise ValueError(f"semantic object guidance exceeds {object_limit} classes")
            next_plan = retain_gameplay_plan(policy._gameplay_plan, accepted["gameplay_plan"])
            next_indicators = (copy.deepcopy(policy._objective_indicators)
                if stale_context else merge_objective_indicators(
                    policy._objective_indicators, accepted["objective_indicators"]))
            # The response is validated before applying it at this observation boundary.
            # Keep the authoritative detector, explorer and execution records in place.
            float(source["source_timestamp_s"])
            staged = copy.copy(policy)
            staged._objective_indicators = next_indicators
            staged._gameplay_plan = next_plan
            staged._episode_memory = copy.deepcopy(getattr(policy, "_episode_memory", []))
            staged._confirmed_lesson_provenance = copy.deepcopy(
                getattr(policy, "_confirmed_lesson_provenance", []))
            staged.explorer.install_control_bindings(
                accepted["controls"], *policy.strategy_controls())
            accepted["controls"]["movement"] = copy.deepcopy(
                staged.explorer.brief["movement_bindings"])
            accepted["controls"]["motion"] = ("discrete" if staged.explorer._discrete_movement
                else "continuous")
            policy_definition = {key: accepted.get(key) for key in (
                "gameplay_policy", "controls", "behaviour_sequence", "guidance")}
            accepted["policy_id"] = blake2b(json.dumps(policy_definition, sort_keys=True,
                separators=(",", ":")).encode(), digest_size=8).hexdigest()
            tactic_definition = {**policy_definition}
            for key in ("behaviour_sequence", "guidance"):
                tactic_definition[key] = [{field: value for field, value in row.items()
                    if field != "priority"} for row in (tactic_definition[key] or ())]
            if tactic_definition["behaviour_sequence"] or tactic_definition["guidance"]:
                tactic_definition.pop("gameplay_policy")
            accepted["tactic_id"] = blake2b(json.dumps(tactic_definition, sort_keys=True,
                separators=(",", ":")).encode(), digest_size=8).hexdigest()
            staged.behaviour.install(accepted)
            outputs = (accepted["guidance"], accepted.get("behaviour_sequence"),
                accepted["controls"].get("actions"))
            prior_outputs = (current_strategy.get("guidance"),
                current_strategy.get("behaviour_sequence"),
                (current_strategy.get("controls") or {}).get("actions"))
            result.update(state="completed", guidance_count=len(accepted["guidance"]),
                named_action_count=len(accepted["controls"].get("actions", ())),
                policy_output_applied=any((output or ()) != (prior or ())
                    for output, prior in zip(outputs, prior_outputs)), **accepted)
            if self.prompt_variant == "v9":
                result.update(accepted_object_registry=copy.deepcopy(diagnostic_v9_objects),
                    accepted_object_aliases=copy.deepcopy(diagnostic_v9_aliases),
                    object_rejections=copy.deepcopy(diagnostic_v9_rejections),
                    object_registry_applied=not stale_context)
            source_timestamp_s = float(source["source_timestamp_s"])
            previous_score_time = (policy._last_measurements or {}).get(
                "score_observed_at_s")
            if previous_score_time is None:
                previous_score_time = policy._last_measurement_source_timestamp_s
            score_valid = (isinstance(accepted.get("score"), (int, float)) and
                not isinstance(accepted.get("score"), bool) and
                math.isfinite(float(accepted["score"])))
            source["measurement_interval_s"] = (
                [float(previous_score_time), source_timestamp_s]
                if score_valid and isinstance(previous_score_time, (int, float)) and
                    float(previous_score_time) < source_timestamp_s else None)
            source["indicator_measurement_intervals"] = {
                str(row["name"]): [float(row["observed_at_s"]), source_timestamp_s]
                for row in (policy._last_measurements or {}).get("indicator_values", ())
                if isinstance(row, dict) and isinstance(row.get("name"), str) and
                isinstance(row.get("value"), (int, float)) and
                isinstance(row.get("observed_at_s"), (int, float)) and
                float(row["observed_at_s"]) < source_timestamp_s}
            from .gameplay import GcaV4GameplayMixin
            measurements = ({"indicator_values": [], "resource_values": [],
                "gameplay_failures": []} if stale_context else
                GcaV4GameplayMixin._apply_strategic_measurements(
                    staged, accepted, source, observation, defer_credit=True))
            measurements["request_id"] = source["request_id"]
            measurements["source_observation_id"] = source["source_observation_id"]
            target_feedback = ([] if stale_context else
                staged.behaviour.apply_measurement_feedback(measurements))
            if not stale_context and target_feedback:
                policy_feedback = staged._last_measurements.get("policy_feedback", {})
                policy_feedback["objective_outcomes"] = [{key: row.get(key) for key in (
                    "action_id", "class_id", "target_id", "outcome",
                    "achievement_confirmed", "gameplay_failure_confirmed",
                    "attributed_indicator_changes", "attributed_resource_indicator_changes")}
                    for row in target_feedback[-3:]]
            if not stale_context:
                staged._credit_strategic_measurements(measurements, target_feedback)
            action_records = getattr(staged, "_action_records", {})
            verified_target_feedback = []
            for row in target_feedback:
                if row.get("achievement_confirmed"):
                    action_record = action_records.get(str(row.get("action_id")))
                    objective_evidence = {"indicators": row.get(
                        "attributed_indicator_changes", {}), "resources": row.get(
                        "attributed_resource_indicator_changes", {})}
                    if (action_record is not None and action_record.get("status") == "completed"
                            and any(objective_evidence.values())):
                        verified_target_feedback.append((row, action_record,
                            objective_evidence))
            from .episode_memory import (_apply_memory_updates,
                confirmed_lesson_entry_ids,
                apply_memory_updates_compacted)
            external_memory_updates = list(accepted.get("memory_updates", ()))
            memory_index = {row["id"]: row for row in staged._episode_memory}
            objective_entry = {"op": "UPDATE", "entry_id": "current-objective",
                "category": "MECHANICS", "content": next_plan}
            if "current-objective" not in memory_index:
                objective_entry = {"op": "ADD", "id": "current-objective",
                    "category": "MECHANICS", "content": next_plan}
            internal_memory_updates = [] if stale_context else (
                [objective_entry] if next_plan else [])
            for row, action_record, objective_evidence in verified_target_feedback:
                entry_id = f"verified-{source['request_id'][:16]}-{row['action_id'][:12]}"
                action = action_record.get("accepted_action") or action_record.get("action") or {}
                inputs = ", ".join([*action.get("keys", ()), *action.get("buttons", ())])
                lesson = (f"Verified {row['behaviour']} of {row['descriptor']}: {row['outcome']} "
                    f"using {inputs or 'native input'}; objective changes {objective_evidence}.")
                if action_record.get("start_conditions"):
                    lesson += " Stage preconditions: " + json.dumps(
                        action_record["start_conditions"], ensure_ascii=False,
                        separators=(",", ":"))
                lesson = " ".join(lesson[:1200].split())
                internal_memory_updates.append({"op": "ADD", "id": entry_id,
                    "category": "TECHNIQUES", "content": lesson})
                staged._confirmed_lesson_provenance.append({
                    "entry_id": entry_id, "action_id": row["action_id"],
                    "measurement_request_id": source["request_id"],
                    "execution_status": action_record.get("status"),
                    "verified_content": lesson,
                    "objective_evidence": objective_evidence})
            # Include generated objective/achievement entries in the same 32-op
            # limit as model proposals. Retain the newest verified outcomes.
            internal_memory_updates = (internal_memory_updates[:1] +
                internal_memory_updates[1:][-31:])
            external_memory_updates = external_memory_updates[:max(0,
                32 - len(internal_memory_updates))]
            memory_updates = [*internal_memory_updates, *external_memory_updates]
            memory_rejections = 0
            valid_updates = []
            previous_memory = staged._episode_memory
            validation_memory = previous_memory
            reconciled_provenance = staged._confirmed_lesson_provenance
            for memory_update in memory_updates:
                try:
                    candidate = _apply_memory_updates(previous_memory,
                        [*valid_updates, memory_update], enforce_budget=False)
                    reconciled_provenance = self._reconcile_lesson_provenance(
                        reconciled_provenance, validation_memory, candidate, memory_update)
                    validation_memory = candidate
                    valid_updates.append(memory_update)
                except (TypeError, ValueError, KeyError):
                    memory_rejections += 1
            if valid_updates:
                try:
                    staged._episode_memory, _memory_info = apply_memory_updates_compacted(
                        previous_memory, valid_updates,
                        strategic_objective=next_plan,
                        evidence_entry_ids=confirmed_lesson_entry_ids(
                            validation_memory, reconciled_provenance, enforce_budget=False) | {
                                row["id"] for row in validation_memory if row["category"] == "FAILURES"
                                and row["content"] == policy._verified_failure_lessons.get(row["id"])})
                    staged._confirmed_lesson_provenance = self._reconcile_lesson_provenance(
                        reconciled_provenance, validation_memory,
                        staged._episode_memory, {"op": "COMPACTION"})
                except (TypeError, ValueError, KeyError):
                    memory_rejections += len(valid_updates)
            result["memory_update_rejections"] = memory_rejections
            staged._last_measurement_source_timestamp_s = measurements.get(
                "score_observed_at_s", policy._last_measurement_source_timestamp_s)

            # Publish the updated strategic fields after applying native effects.
            policy._gameplay_plan = staged._gameplay_plan
            policy._objective_indicators = next_indicators
            policy._episode_memory = staged._episode_memory
            policy._verified_failure_lessons = {row["id"]: row["content"] for row in policy._episode_memory
                if row["category"] == "FAILURES" and
                row["content"] == policy._verified_failure_lessons.get(row["id"])}
            policy._confirmed_lesson_provenance = staged._confirmed_lesson_provenance
            policy._last_score = staged._last_score
            policy._last_measurements = staged._last_measurements
            policy._action_records = staged._action_records
            policy._action_history = staged._action_history
            policy._processed_measurement_ids = staged._processed_measurement_ids
            policy._processed_measurement_id_set = staged._processed_measurement_id_set
            policy._last_measurement_source_timestamp_s = staged._last_measurement_source_timestamp_s
            if next_v9_objects is not None:
                policy._v9_objects = next_v9_objects
                policy._v9_object_aliases = next_v9_aliases or {}
                policy._v9_rejections = prompt_v9.consolidate_policy_rejections(
                    [{**row, "response_request_id": source["request_id"]}
                        for row in next_v9_rejections or ()], getattr(policy, "_v9_rejections", ()))
            if not stale_context and self.prompt_variant == "v9":
                policy._assess_strategic_measurement(
                    measurements, target_feedback, current_strategy.get("policy_id"))
                if current_strategy.get("tactic_id") != accepted.get("tactic_id"):
                    policy._clear_strategic_stagnation()
                    policy._strategic_progress_at_s = float(observation.t)
            cursor_end = source.get("outcome_cursor_end")
            if type(cursor_end) is int:
                self.outcome_cursor = max(self.outcome_cursor, cursor_end)
                result["outcome_cursor_applied"] = cursor_end
            self.last_applied_request_id = source["request_id"]
            policy._emit_debug_event("gca_v4.measurement", {
                **measurements, "source_observation_id": source["source_observation_id"],
                "source_timestamp_s": source["source_timestamp_s"],
                "target_feedback": target_feedback})
        except _StrategicRequestDeferred as error:
            self.next_at = source.get("deadline_before_request_s", self.next_at)
            policy._emit_debug_event("gca_v4.strategy", {**source, "state": "deferred",
                "reason": str(error),
                "response_observed_at_s": float(observation.t)})
            return
        except (Exception, asyncio.CancelledError) as error:
            incomplete = getattr(error, "finish_reason", None) is not None
            result.update(state="incomplete" if incomplete else (
                "invalid" if result["model_response_received"] else "failed"),
                raw_text=getattr(error, "raw_text", None),
                finish_reason=getattr(error, "finish_reason", None),
                error=f"{type(error).__name__}: {error}"[:350])
            if isinstance(error, asyncio.CancelledError):
                result.update(state="cancelled", reason="strategic_request_cancelled")
        measurement_finished = getattr(policy.behaviour,
            "strategic_measurement_finished", None)
        if source is not None and callable(measurement_finished):
            measurement_finished(source["request_id"],
                success=result["state"] == "completed")
        policy._emit_debug_event("model.response", {
            **source, **result, "response_observed_at_s": float(observation.t)})
        policy._emit_debug_event("gca_v4.strategy", {
            **source, "state": result["state"], "guidance_count": result.get("guidance_count", 0),
            "named_action_count": result.get("named_action_count", 0),
            "policy_stage_count": len(result.get("behaviour_sequence", ())),
            "policy_output_applied": result.get("policy_output_applied", False),
            "reason": result.get("reason") or source.get("obsolete_reason"),
            "error": result.get("error"), "response_observed_at_s": float(observation.t),
            "accepted_object_registry": copy.deepcopy(
                result.get("accepted_object_registry", {})),
            "accepted_object_aliases": copy.deepcopy(
                result.get("accepted_object_aliases", {})),
            "object_rejections": copy.deepcopy(result.get("object_rejections", [])),
            "object_registry_applied": result.get("object_registry_applied")})

    @staticmethod
    def _merge_obsolete_guidance(current, reusable, *, current_objects=None,
            current_aliases=None, obsolete_objects=None, obsolete_aliases=None):
        """Merge reusable definitions by canonical class and visual descriptor.

        Existing guidance is the accepted live definition, so it wins a behaviour
        conflict from a response that completed after its context became obsolete.
        Compatible definitions can raise priority without replacing that behaviour.
        """
        current_objects = current_objects or {}
        obsolete_objects = obsolete_objects or {}

        def canonical(identifier, aliases, objects):
            seen = set()
            while identifier in aliases and identifier not in seen:
                seen.add(identifier)
                identifier = aliases[identifier]
            return identifier if identifier in objects else None

        def descriptor(row):
            target = row.get("target") or {}
            return tuple(target.get(name) for name in ("colour", "shape", "size"))

        def class_for(row, objects, aliases):
            identity = descriptor(row)
            match = next((identifier for identifier, definition in objects.items()
                if tuple(definition.get(name) for name in ("colour", "shape", "size")) ==
                    identity), None)
            return canonical(match, aliases, objects) if match is not None else None

        merged = []
        by_descriptor = {}
        by_class = {}
        for source_rows, objects, aliases, is_current in (
                (tuple(current or ()), current_objects, current_aliases or {}, True),
                (tuple(reusable or ()), obsolete_objects, obsolete_aliases or {}, False)):
            for row in source_rows:
                if not isinstance(row, Mapping):
                    continue
                copy_row = copy.deepcopy(dict(row))
                behaviour = str(copy_row.get("behaviour") or "")
                target_descriptor = descriptor(copy_row)
                if not behaviour or not target_descriptor[0]:
                    continue
                declared_class = copy_row.get("class_id")
                class_id = declared_class or class_for(copy_row, objects, aliases)
                existing_index = (by_class.get(class_id) if declared_class else
                    by_descriptor.get(target_descriptor))
                if existing_index is None and class_id is not None:
                    existing_index = by_class.get(class_id)
                if existing_index is None:
                    if not declared_class:
                        by_descriptor[target_descriptor] = len(merged)
                    if class_id is not None:
                        by_class[class_id] = len(merged)
                    merged.append(copy_row)
                    continue
                existing = merged[existing_index]
                if behaviour == existing.get("behaviour"):
                    if isinstance(copy_row.get("priority"), (int, float)):
                        existing["priority"] = max(float(existing.get("priority", 0)),
                            float(copy_row["priority"]))
                elif not is_current:
                    # The live definition remains authoritative on conflict.
                    continue
                # Keep the live canonical identity even when the obsolete registry
                # used an alias or a different identifier for the same descriptor.
                if class_id is not None and existing_index not in by_class.values():
                    by_class[class_id] = existing_index
        return merged

    async def close(self, policy):
        self._publication = None
        self._cancel_schedule()
        task, source = self.inflight, self.source
        if task is not None and task.done():
            from types import SimpleNamespace
            self.harvest(policy, SimpleNamespace(t=float(
                (source or {}).get("source_timestamp_s", 0.0))))
            task, source = self.inflight, self.source
        self.inflight = self.source = None
        self.source_frame = None
        if task is not None and hasattr(task, "cancel"):
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
            policy._emit_debug_event("model.response", {
                **source, "state": "cancelled", "reason": "episode_finished",
                "model_response_received": False})
            policy._emit_debug_event("gca_v4.strategy", {
                **source, "state": "cancelled", "reason": "episode_finished"})
        self._completed_obsolete.clear()


# V8 response normalization lives here; no script catalogue or executor is involved.
import math
import re
from typing import Any, Mapping

MAX_GAMEPLAY_PLAN_WORDS = 50
_NON_SCORE_INDICATOR_NAME = re.compile(
    r"\b(?:hp|health|lives?|energy|mana|shield|armou?r|ammo|fuel)\b", re.I)


def _v9_indicator_definitions(indicators, public_instructions, rejections):
    """Resolve direction from public rules when available, leaving unknown goals uncertain."""
    sentences = re.split(r"[.!?;\n]+", public_instructions.casefold())
    definitions = []
    for row in indicators:
        name = row["name"].casefold()
        label = rf"(?<!\w){re.escape(name)}(?!\w)"
        relevant = [sentence for sentence in sentences if re.search(label, sentence)]
        survival = any(re.search(r"\b(?:before|ends?|loses?|loss|dies|game over)\b", sentence)
            and re.search(label + r"\s+(?:runs? out|reaches?\s+(?:0|zero)\b|"
                r"is (?:depleted|exhausted)|deplet(?:es|ed))", sentence) for sentence in relevant)
        increase = any(re.search(r"\b(?:increase|maximize|maximise|raise|restore)\s+"
            r"(?:the |your )?" + label, sentence) for sentence in relevant)
        decrease = any(re.search(r"\b(?:decrease|reduce|minimize|minimise|lower)\s+"
            r"(?:the |your )?" + label, sentence) for sentence in relevant)
        if row["kind"] == "score":
            purpose, direction = "score", "increase"
        elif survival:
            purpose, direction = "survival_resource", "increase"
        else:
            purpose = ("health" if re.search(r"\b(?:health|hp|lives?|shield)\b", name)
                else "resource" if _NON_SCORE_INDICATOR_NAME.search(name) or
                    re.search(r"\b(?:battery|power|currency)\b", name)
                else "progress" if re.search(r"\b(?:progress|floor|level|wave|stage)\b", name)
                else "unknown")
            direction = ("increase" if increase else "decrease") if increase != decrease else None
        semantics = dict(row["reward_semantics"])
        status = "rule_grounded" if direction else "uncertain"
        if direction and semantics["direction"] != direction:
            rejections.append({"field": "objective_indicators", "class_id": name,
                "attributes": ["direction"], "reason": "proposed direction contradicts the public objective",
                "validated_direction": direction})
            semantics = {key: value for key, value in semantics.items() if key != "target_range"}
            semantics["direction"] = direction
        elif not direction and (purpose == "progress" or purpose in {"health", "resource"}
                and semantics["direction"] != "decrease"):
            status = "declared"
        definitions.append({**row, "reward_semantics": semantics,
            "purpose": purpose, "semantic_status": status})
    return definitions


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def retain_gameplay_plan(current: str, proposed: str) -> str:
    current = current if isinstance(current, str) else ""
    if not isinstance(proposed, str) or not proposed.strip():
        return current
    if len(proposed) > 700 or len(proposed.split()) > MAX_GAMEPLAY_PLAN_WORDS:
        raise ValueError("gameplay_plan must be a string of at most 50 words")
    return proposed.strip()


def validate_objective_indicators(value: Any, *, allow_unlocated=False) -> list[dict[str, Any]]:
    if not isinstance(value, list) or len(value) > 24:
        raise ValueError("objective indicators must be an array of at most 24 regions")
    normalized = {}
    for index, region in enumerate(value):
        if (not isinstance(region, Mapping) or
                not {"name", "kind"}.issubset(region) or
                set(region) - {"name", "kind", "bbox_normalized", "reward_semantics",
                    "purpose", "semantic_status"}):
            raise ValueError(f"objective indicator {index} has an invalid shape")
        name = region["name"].strip() if isinstance(region["name"], str) else ""
        kind, box = region["kind"], region.get("bbox_normalized")
        if not name or len(name) > 80 or kind not in {"score", "resource"}:
            raise ValueError(f"objective indicator {index} has an invalid name or kind")
        location = {}
        if box is not None or not allow_unlocated:
            if (not isinstance(box, (list, tuple)) or len(box) != 4 or
                    any(not _is_number(item) or not 0 <= float(item) <= 1 for item in box)):
                raise ValueError(f"objective indicator {index} has an invalid bbox")
            x0, y0, x1, y1 = map(float, box)
            if x1 <= x0 or y1 <= y0:
                raise ValueError(f"objective indicator {index} has a zero-area bbox")
            location["bbox_normalized"] = [x0, y0, x1, y1]
        if kind == "score" and _NON_SCORE_INDICATOR_NAME.search(name):
            kind = "resource"
        semantics = region.get("reward_semantics") or {"direction": "increase"}
        if (not isinstance(semantics, Mapping) or set(semantics) - {"direction", "target_range", "group"} or
                semantics.get("direction") not in {"increase", "decrease", "maintain", "target_range"}):
            raise ValueError(f"objective indicator {index} has invalid reward semantics")
        direction, target, group = semantics["direction"], semantics.get("target_range"), semantics.get("group")
        if direction == "target_range":
            if (not isinstance(target, (list, tuple)) or len(target) != 2 or
                    not all(_is_number(item) for item in target) or float(target[0]) > float(target[1])):
                raise ValueError(f"objective indicator {index} needs an ordered target_range")
        elif target is not None:
            raise ValueError(f"objective indicator {index} target_range requires that direction")
        if group is not None and (not isinstance(group, str) or not group.strip() or len(group) > 40):
            raise ValueError(f"objective indicator {index} has an invalid group")
        normalized_semantics = {"direction": direction}
        if target is not None:
            normalized_semantics["target_range"] = [float(target[0]), float(target[1])]
        if group is not None:
            normalized_semantics["group"] = group.strip()
        metadata = {}
        for key, options in (("purpose", {"score", "survival_resource", "health",
                "resource", "progress", "unknown"}),
                ("semantic_status", {"rule_grounded", "declared", "uncertain"})):
            if key in region:
                if not isinstance(region[key], str) or region[key] not in options:
                    raise ValueError(f"objective indicator {index} has invalid {key}")
                metadata[key] = region[key]
        normalized[name.casefold()] = {"name": name, "kind": kind, **metadata,
            **location, "reward_semantics": normalized_semantics}
    return list(normalized.values())


def merge_objective_indicators(existing: Any, discovered: Any) -> list[dict[str, Any]]:
    prior = validate_objective_indicators(existing, allow_unlocated=True)
    fresh = validate_objective_indicators(discovered, allow_unlocated=True)
    merged = {}
    for row in (*prior, *fresh):
        key = row["name"].casefold()
        merged[key] = {**merged.get(key, {}), **row}
    fresh_names = {row["name"].casefold() for row in fresh}
    rows = sorted(merged.values(), key=lambda row: (
        {"score": 0, "resource": 1}.get(row["kind"], 2),
        row["name"].casefold() not in fresh_names))
    return rows[:24]
