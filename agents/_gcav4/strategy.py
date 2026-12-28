"""Single-flight V9 requests and observation-bound response application."""
import asyncio
from collections import deque
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from uuid import uuid4

from . import prompt_v9


TEXT_INPUT_TOKEN_BUDGET = 3000


class Strategy:
    def __init__(self, *, max_images=4):
        self.inflight = None
        self.source = None
        self.source_frame = None
        self.next_at = 0.0
        self.max_images = max(1, int(max_images))
        self.frames = deque(maxlen=max(32, self.max_images * 8))
        self.last_frame_at = float("-inf")
        self.last_applied_request_id = None

    @staticmethod
    def _gameplay_feedback(policy):
        matches = []
        effective_priority = getattr(policy.behaviour, "_effective_priority",
            lambda _descriptor, priority: priority)
        for behaviour, descriptor, objects, priority in policy.behaviour.visible:
            values = tuple(descriptor or ())
            target = {"colour": values[0] if len(values) > 0 else None,
                      "shape": values[1] if len(values) > 1 else None,
                      "size": values[2] if len(values) > 2 else None}
            matches.append({"behaviour": behaviour, "target_descriptor": target,
                "detected_object_count": len(objects), "priority":
                    effective_priority(values, priority)})
        player = policy.behaviour.player
        selected = getattr(policy.behaviour, "selected_target", None)
        selected_target = None
        if selected is not None:
            kind, descriptor, target_id = selected
            current = next((obj for group, identity, objects, _priority in
                policy.behaviour.visible if group == kind and identity == descriptor
                for obj in objects if obj.id == target_id), None)
            if current is not None:
                relative = ([round((current.point[0] - player.point[0]) /
                    max(1, policy.behaviour.viewport[0]), 3),
                    round((current.point[1] - player.point[1]) /
                    max(1, policy.behaviour.viewport[1]), 3)] if player else None)
                selected_target = {"behaviour": kind, "target_id": target_id,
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
                ("action_id", "source_observation_id") if key in record}}
            nested = record.get("outcomes")
            if isinstance(nested, (list, tuple)):
                flattened = []
                for child in nested:
                    flattened.extend(flatten_outcomes(child, context))
                if flattened:
                    return flattened
            if not record.get("behaviour") or not record.get("outcome"):
                return []
            descriptor = record.get("descriptor", record.get("target_descriptor"))
            if isinstance(descriptor, Mapping):
                descriptor = (descriptor.get("colour"), descriptor.get("shape"),
                    descriptor.get("size"))
            if isinstance(descriptor, list):
                descriptor = tuple(descriptor)
            return [{**context, **record, "descriptor": descriptor}]

        evidence = [row for record in policy.behaviour.evidence
            for row in flatten_outcomes(record)]
        grouped = {}
        for row in evidence:
            descriptor = row.get("descriptor")
            key = (row.get("behaviour"), tuple(descriptor or ()), row.get("outcome"))
            if key not in grouped:
                grouped[key] = {**row, "count": 0,
                    "target_descriptor": dict(zip(("colour", "shape", "size"),
                        descriptor or (None, None, None)))}
            grouped[key]["count"] += 1
        significant = [row for row in evidence if row.get("outcome") in {
            "collected", "achievement_confirmed", "interaction_completed",
            "gameplay_failure_confirmed", "blocked_movement", "target_lost"}]
        outcomes = list(grouped.values())[-12:]
        outcomes.extend({**row, "recent": True} for row in significant[-4:])
        return {
            "behaviour_outcomes": outcomes,
            "current_matches": matches,
            "player_located": player is not None,
            "player_location_source": policy.behaviour.localization_source,
            "player_position_normalized": [round(value / size, 3) for value, size in
                zip(player.point, policy.behaviour.viewport)] if player else None,
            "selected_target": selected_target,
            "navigation": {"mode": mode, "route_available": route_available,
                "repeated_blocked_transitions": repeated_blocked,
                "recovery_active": mode in {"astar", "frontier"},
                "selected_target_failure_count": selected_failures},
            "measurements": policy._last_measurements,
        }

    @staticmethod
    def _prepare_frames(entries, *, max_images, candidates=(), source_observation_id=None):
        """Prepare selected screenshots off-thread, preserving chronological order."""
        from .strategic_images import prepare_strategic_screenshot

        ordered = Strategy._select_representative_frames(entries, max_images=max_images)
        prepared = []
        with TemporaryDirectory(prefix="gca-v9-images-") as directory:
            root = Path(directory)
            for index, (_timestamp, identifier, source) in enumerate(ordered):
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
                prepared.append((identifier, image_path.read_bytes()))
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
        for _timestamp, _identifier, source in ordered:
            raw = bytes(source) if isinstance(source, (bytes, bytearray)) else Path(source).read_bytes()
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
    def _fit_text_budget(system_prompt, prompt, *, tokenizer=None, model="gca-v8"):
        """Fit V9 text to the V3.x 3,000-token budget; images are excluded."""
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
            # Match V3: load the model tokenizer from the local cache when present;
            # ContextManager keeps its conservative estimator as the fallback.
            tokenizer = model
        manager = ContextManager(model=model, context_capacity=TEXT_INPUT_TOKEN_BUDGET,
            fallback_capacity=TEXT_INPUT_TOKEN_BUDGET, tokenizer=tokenizer)

        def count(value):
            return manager.estimate({"messages": [
                {"role": "system", "content": str(system_prompt)},
                {"role": "user", "content": str(value)}]}).total_input_tokens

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

        fitted = str(prompt)
        total = count(fitted)
        if total <= TEXT_INPUT_TOKEN_BUDGET:
            return fitted, total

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

        # Retain game rules while reducing their least useful middle detail.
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
            raise ValueError("essential V9 request text exceeds the 3000-token budget")
        return fitted, total

    @staticmethod
    def _snapshot(policy, observation):
        game = policy._context.game
        notes = getattr(getattr(getattr(game, "player", None), "context", None),
            "control_notes", "")
        keys, buttons = policy.strategy_controls()
        guidance = copy.deepcopy(policy.behaviour.strategy or {})
        player = policy.behaviour.player
        feedback = Strategy._gameplay_feedback(policy)
        measurements = copy.deepcopy(policy._last_measurements or {})
        controls = {"bindings": guidance.get("controls"),
            "allowed_keys": sorted(keys), "mouse_buttons": sorted(buttons)}
        memory = {"retained_findings": guidance.get("strategic_findings", ""),
            "persistent_guidance": guidance.get("guidance", []),
            "persistent_semantic": getattr(policy, "_persistent_memory", ""),
            "episode": copy.deepcopy(getattr(policy, "_episode_memory", []))}
        return {
            "game_name": (getattr(game, "game_name", None) or getattr(game, "name", None) or
                getattr(game, "game_id", None) or "unknown"),
            "game_rules": str(getattr(game, "game_rules", "") or
                getattr(game, "description", "") or ""),
            "notes": str(notes or ""), "guidance": guidance, "feedback": feedback,
            "measurements": measurements, "controls": controls, "memory": memory,
            "gameplay_plan": str(policy._gameplay_plan or "(no plan yet)"),
            "visual_candidates": getattr(policy.behaviour, "visual_candidates",
                lambda _identifier: [])(str(observation.observation_id or "")),
            "objective_indicators": copy.deepcopy(policy._objective_indicators),
            "max_words": int(policy._strategic_max_words),
            "model": getattr(policy.client, "model", "gca-v8"),
        }

    @staticmethod
    def _build_prompt(snapshot):
        compact = lambda value: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        guidance, measurements = snapshot["guidance"], snapshot["measurements"]
        controls = snapshot["controls"]
        guidance_rows = {}
        for row in guidance.get("guidance", []):
            identity = (row.get("behaviour"), compact(row.get("target")))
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
            "values": measurements.get("indicator_values", []),
            "timestamps": measurements.get("indicator_timestamps", {})}
        controls["public_descriptions"] = snapshot["notes"]
        memory = Strategy._compact_memory(snapshot["memory"])
        return prompt_v9.USER.format(
            game_name=snapshot["game_name"], game_rules=snapshot["game_rules"],
            available_controls=compact(controls), current_strategy=compact(current_strategy),
            visual_candidates=compact(snapshot.get("visual_candidates", [])),
            measurements=compact(measurements),
            gameplay_feedback=compact(snapshot["feedback"]),
            memory=compact(memory))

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
    def _prepare_request(snapshot, entries, max_images):
        system_prompt = prompt_v9.SYSTEM.format(max_words=snapshot["max_words"])
        candidates = Strategy._prioritize_visual_candidates(snapshot)
        fitted = None
        # Candidate annotations and their text representations must be selected
        # together. Retry smaller prioritized sets until the textual budget fits.
        for count in range(len(candidates), -1, -1):
            request_snapshot = {**snapshot,
                "visual_candidates": candidates[:count]}
            prompt = Strategy._build_prompt(request_snapshot)
            try:
                prompt, input_tokens = Strategy._fit_text_budget(system_prompt, prompt,
                    model=snapshot["model"])
            except ValueError:
                if count == 0:
                    raise
                continue
            fitted = request_snapshot, prompt, input_tokens
            break
        if fitted is None:
            raise ValueError("V9 request could not be fitted to the prompt budget")
        request_snapshot, prompt, input_tokens = fitted
        images = Strategy._prepare_frames(entries, max_images=max_images,
            candidates=request_snapshot.get("visual_candidates", ()),
            source_observation_id=snapshot.get("source_observation_id"))
        return system_prompt, prompt, images, input_tokens

    @staticmethod
    def _prioritize_visual_candidates(snapshot):
        """Order current-frame candidates by strategic relevance before compaction."""
        rows = list(snapshot.get("visual_candidates", ()) or ())
        feedback = snapshot.get("feedback", {}) or {}
        selected = feedback.get("selected_target") or {}
        selected_id = selected.get("target_id")
        selected_behaviour = selected.get("behaviour")
        matches = feedback.get("current_matches", ()) or ()
        priorities = {}
        for row in matches:
            descriptor = row.get("target_descriptor") or {}
            key = (row.get("behaviour"), descriptor.get("colour"),
                descriptor.get("shape"), descriptor.get("size"))
            priorities[key] = max(priorities.get(key, 0.0),
                float(row.get("priority", 0.0) or 0.0))
        guidance = (snapshot.get("guidance", {}) or {}).get("guidance", ())

        def rank(row):
            descriptor = row.get("descriptor", {})
            behaviours = tuple(row.get("behaviours", ()))
            best_priority = max((priorities.get((kind, descriptor.get("colour"),
                descriptor.get("shape"), descriptor.get("size")), 0.0)
                for kind in behaviours), default=0.0)
            guided = any(item.get("behaviour") in behaviours and
                item.get("target") == descriptor for item in guidance)
            return (row.get("detector_id") == selected_id,
                "player" in behaviours,
                "avoid" in behaviours,
                selected_behaviour in behaviours if selected_behaviour else False,
                bool(behaviours) or guided, best_priority,
                row.get("confidence", 0.0))

        return sorted(rows, key=rank, reverse=True)

    async def _prepare_and_request(self, client, snapshot, entries, *, max_images,
                                   request_id, elapsed_s, source_observation_id=None):
        snapshot = {**snapshot, "source_observation_id": source_observation_id}
        system_prompt, prompt, prepared_images, input_tokens = await asyncio.to_thread(
            self._prepare_request, snapshot, entries, max_images)
        reply, latency = await self._request(client, prompt,
            tuple(data for _, data in prepared_images), system_prompt=system_prompt,
            max_words=snapshot["max_words"],
            request_id=request_id,
            observation_ids=tuple(identifier for identifier, _ in prepared_images),
            elapsed_s=elapsed_s)
        return (reply, latency), input_tokens, tuple(identifier for identifier, _ in prepared_images)

    async def _request(self, client, prompt, frames, *, system_prompt=None, max_words,
                       request_id=None, observation_ids=(), elapsed_s=None):
        system_prompt = system_prompt or prompt_v9.SYSTEM.format(max_words=max_words)
        with TemporaryDirectory(prefix="gca-v9-") as directory:
            paths = []
            for index, frame in enumerate(frames):
                path = Path(directory) / f"{index}.jpg"
                path.write_bytes(frame)
                paths.append(path)
            writer = getattr(client, "debug_writer", None)
            started = time.monotonic()
            prompt_record = {"system_prompt": system_prompt, "prompt": prompt,
                "images": [{"type": "localImage", "path": str(path)} for path in paths]}
            metadata = {"request_id": request_id,
                "episode_id": getattr(getattr(client, "context", None), "episode_id", None),
                "elapsed_s": elapsed_s, "request_started_monotonic": started,
                "request_type": "strategic_v9", "model": getattr(client, "model", None),
                "screenshot_observation_ids": list(observation_ids)}
            try:
                reply, latency = await client.run_structured(prompt=prompt, image_paths=paths,
                    schema=prompt_v9.response_schema(max_words), system_prompt=system_prompt)
            except Exception as error:
                if writer is not None:
                    incomplete = getattr(error, "finish_reason", None) is not None
                    writer.submit(prompt_record, {"raw_text": getattr(error, "raw_text", None),
                        "finish_reason": getattr(error, "finish_reason", None)}, metadata={
                        **metadata, "response_arrived_monotonic": time.monotonic(),
                        "status": "incomplete" if incomplete else "failed",
                        "raw_text": getattr(error, "raw_text", None),
                        "finish_reason": getattr(error, "finish_reason", None),
                        "error": f"{type(error).__name__}: {error}"[:500]})
                raise
            if writer is not None:
                writer.submit(prompt_record, {"raw_text": reply.get("text"),
                    "parsed": reply.get("parsed"), "finish_reason": reply.get("finish_reason"),
                    "usage": reply.get("usage", {}), "latency_s": latency}, metadata={
                    **metadata, "response_arrived_monotonic": time.monotonic(),
                    "response_elapsed_s": (float(elapsed_s) + float(latency)
                        if isinstance(elapsed_s, (int, float)) else None),
                    "status": "received", "raw_text": reply.get("text"),
                    "finish_reason": reply.get("finish_reason"), "parsed": reply.get("parsed")})
            return reply, latency

    def submit(self, policy, observation, *, active):
        if not active or policy.client is None:
            return
        now = float(observation.t)
        frame = observation.image_bytes
        if frame is None and observation.screenshot_path:
            frame = observation.screenshot_path
        if frame is None:
            return
        observation_id = str(observation.observation_id or "")
        if now - self.last_frame_at >= policy._strategic_screenshot_frequency_s:
            self.frames.append((now, observation_id, frame))
            self.last_frame_at = now
        if self.inflight is not None or now < self.next_at:
            return
        entries = [row for row in self.frames if row[1] != observation_id]
        entries.append((now, observation_id, frame))
        entries = sorted(entries, key=lambda row: float(row[0]))
        snapshot = self._snapshot(policy, observation)
        feedback_count = len(snapshot["feedback"]["behaviour_outcomes"])
        source = {"request_id": uuid4().hex, "request_type": "strategic_v9",
            "prompt_variant": "v9", "source_observation_id": observation_id,
            "model": getattr(policy, "strategic_model_id", None), "source_timestamp_s": now,
            "started_at": time.monotonic(), "feedback_count": feedback_count,
            "image_index": [{"observation_id": identifier} for _, identifier, _ in entries],
            "source_viewport": tuple(policy.behaviour.viewport),
            "score_generation": policy._score_context_generation}
        source["visual_candidates"] = copy.deepcopy(snapshot["visual_candidates"])
        self.source = source
        self.source_frame = frame
        policy._emit_debug_event("gca_v4.semantic_grounding", {
            "state": "opportunity", "source_observation_id": observation_id,
            "candidate_count": len(snapshot["visual_candidates"])})
        self.next_at = now + policy._strategic_interval_s
        policy._emit_debug_event("model.request.created", {
            **source, "state": "started", "request_sent": True})
        self.inflight = asyncio.create_task(self._prepare_and_request(policy.client, snapshot,
            tuple(entries), max_images=self.max_images, request_id=source["request_id"],
            elapsed_s=now, source_observation_id=observation_id), name="gca-v9-strategy")

    def harvest(self, policy, observation):
        task = self.inflight
        if task is None or not task.done():
            return
        source = self.source
        source_frame = self.source_frame
        self.inflight = self.source = None
        self.source_frame = None
        result = {"state": "failed", "model_response_received": False}
        semantic_grounding_result = None
        try:
            (reply, latency), input_tokens, image_ids = task.result()
            source["image_index"] = [{"observation_id": identifier} for identifier in image_ids]
            result.update(model_response_received=True, latency_s=latency,
                usage=reply.get("usage"), prompt_text_tokens=input_tokens)
            if source["request_id"] == self.last_applied_request_id:
                raise ValueError("duplicate V9 measurement response")
            if source["score_generation"] != policy._score_context_generation:
                raise ValueError("obsolete gameplay context")
            old_player = (policy.behaviour.strategy or {}).get("player")
            accepted = prompt_v9.validate(reply["parsed"], *policy.strategy_controls(),
                max_words=policy._strategic_max_words, previous_player=old_player)
            candidates = tuple(source.get("visual_candidates", ()))
            candidate_ids = {row["candidate_id"] for row in candidates}
            candidate_guidance = []
            for row in accepted.get("semantic_objects", ()):
                if row["candidate_id"] is not None and row["candidate_id"] not in candidate_ids:
                    raise ValueError("semantic object references a candidate outside the submitted screenshot")
                if row["candidate_id"] is not None:
                    candidate = next(item for item in candidates
                        if item["candidate_id"] == row["candidate_id"])
                    row["target"] = copy.deepcopy(candidate["descriptor"])
                    x, y, width, height = candidate["bbox"]
                    source_viewport = source.get("source_viewport", policy.behaviour.viewport)
                    viewport_width = max(1, int(source_viewport[0]))
                    viewport_height = max(1, int(source_viewport[1]))
                    row["bbox_normalized"] = [x / viewport_width,
                        y / viewport_height, width / viewport_width,
                        height / viewport_height]
                    if row["behaviour"] is not None:
                        candidate_guidance.append({"behaviour": row["behaviour"],
                            "target": copy.deepcopy(row["target"]),
                            "priority": row["priority"],
                            "action_name": row.get("action_name")})
            # A semantic candidate's detector descriptor is authoritative. Remove
            # semantic guidance that used the model's conflicting descriptor, then
            # merge grounded and explicit guidance by behaviour/descriptor.
            for semantic in accepted.get("semantic_objects", ()):
                if semantic["candidate_id"] is None or semantic["behaviour"] is None:
                    continue
                authoritative = semantic["target"]
                supplied = reply["parsed"].get("semantic_objects", ())
                supplied_row = next((item for item in supplied
                    if item.get("candidate_id") == semantic["candidate_id"]), {})
                original_target = supplied_row.get("target")
                if original_target and original_target != authoritative:
                    accepted["guidance"] = [item for item in accepted["guidance"]
                        if not (item["behaviour"] == semantic["behaviour"] and
                            item["target"] == original_target)]
            merged_guidance = {}
            for row in (*accepted["guidance"], *candidate_guidance):
                identity = (row["behaviour"], json.dumps(row["target"],
                    sort_keys=True, separators=(",", ":")))
                current = merged_guidance.get(identity)
                if current is None or row.get("priority", 0) >= current.get("priority", 0):
                    merged_guidance[identity] = row
            accepted["guidance"] = list(merged_guidance.values())
            if len(accepted["guidance"]) > 12:
                raise ValueError("semantic object guidance exceeds 12 targets")
            next_plan = retain_gameplay_plan(policy._gameplay_plan, accepted["gameplay_plan"])
            next_indicators = merge_objective_indicators(
                policy._objective_indicators, accepted["objective_indicators"])
            # Prepare the entire accepted response against isolated state. Measurement
            # processing can credit UCB arms and update baselines, so it must finish
            # before any live strategy component is replaced.
            staged = copy.copy(policy)
            staged.explorer = copy.deepcopy(policy.explorer)
            staged.behaviour = copy.copy(policy.behaviour)
            for name, value in vars(policy.behaviour).items():
                if name == "motion_detector":
                    setattr(staged.behaviour, name, value)
                else:
                    setattr(staged.behaviour, name, copy.deepcopy(value))
            staged._processed_measurement_ids = deque(
                policy._processed_measurement_ids,
                maxlen=policy._processed_measurement_ids.maxlen)
            staged._processed_measurement_id_set = set(
                policy._processed_measurement_id_set)
            staged._objective_indicators = next_indicators
            staged._gameplay_plan = next_plan
            staged._episode_memory = copy.deepcopy(getattr(policy, "_episode_memory", []))
            staged._confirmed_lesson_provenance = copy.deepcopy(
                getattr(policy, "_confirmed_lesson_provenance", []))
            staged.explorer.install_control_bindings(
                accepted["controls"], *policy.strategy_controls())
            staged.behaviour.install(accepted)
            if accepted.get("semantic_objects") and source_frame is not None:
                import cv2
                import io
                import numpy as np
                from PIL import Image
                if isinstance(source_frame, (bytes, bytearray)):
                    image = Image.open(io.BytesIO(source_frame)).convert("RGB")
                else:
                    image = Image.open(source_frame).convert("RGB")
                bgr = cv2.cvtColor(np.asarray(image), cv2.COLOR_RGB2BGR)
                before_templates = sum(len(rows) for rows in
                    staged.behaviour.detector.appearance_templates.values())
                staged.behaviour.register_semantic_objects(
                    accepted["semantic_objects"], candidates, bgr)
                after_templates = sum(len(rows) for rows in
                    staged.behaviour.detector.appearance_templates.values())
                semantic_grounding_result = {
                    "source_observation_id": source["source_observation_id"],
                    "candidate_count": len(candidates),
                    "identified_object_count": len(accepted["semantic_objects"]),
                    "learned_template_count": max(0, after_templates - before_templates)}
            result.update(state="completed", guidance_count=len(accepted["guidance"]),
                named_action_count=len(accepted["controls"].get("actions", ())), **accepted)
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
            measurements = GcaV4GameplayMixin._apply_strategic_measurements(
                staged, accepted, source, observation)
            measurements["request_id"] = source["request_id"]
            target_feedback = staged.behaviour.apply_measurement_feedback(measurements)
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
                        reward_signal = .2
                    else:
                        continue
                elif row.get("gameplay_failure_confirmed"):
                    reward_signal = -.2
                else:
                    continue
                action = action_records.get(str(row.get("action_id")))
                if action and action.get("arm") is not None:
                    staged.explorer._credit_arm(action["arm"], reward_signal)
            from .episode_memory import apply_memory_updates_compacted
            external_memory_updates = list(accepted.get("memory_updates", ()))
            memory_index = {row["id"]: row for row in staged._episode_memory}
            objective_entry = {"op": "UPDATE", "entry_id": "current-objective",
                "category": "MECHANICS", "content": next_plan}
            if "current-objective" not in memory_index:
                objective_entry = {"op": "ADD", "id": "current-objective",
                    "category": "MECHANICS", "content": next_plan}
            internal_memory_updates = [objective_entry] if next_plan else []
            for row, action_record, objective_evidence in verified_target_feedback:
                entry_id = f"verified-{source['request_id'][:16]}-{row['action_id'][:12]}"
                internal_memory_updates.append({"op": "ADD", "id": entry_id,
                    "category": "TECHNIQUES", "content":
                    f"Verified {row['behaviour']} of {row['descriptor']}: "
                    f"{row['outcome']} with action {row['action_id']} and objective "
                    f"evidence from measurement {source['request_id']}."})
                staged._confirmed_lesson_provenance.append({
                    "entry_id": entry_id, "action_id": row["action_id"],
                    "measurement_request_id": source["request_id"],
                    "execution_status": action_record.get("status"),
                    "objective_evidence": objective_evidence})
            # Include generated objective/achievement entries in the same 32-op
            # limit as model proposals. Retain the newest verified outcomes.
            internal_memory_updates = (internal_memory_updates[:1] +
                internal_memory_updates[1:][-31:])
            external_memory_updates = external_memory_updates[:max(0,
                32 - len(internal_memory_updates))]
            memory_rejections = 0
            for memory_update in (*external_memory_updates, *internal_memory_updates):
                try:
                    staged._episode_memory, _memory_info = apply_memory_updates_compacted(
                        staged._episode_memory, [memory_update],
                        strategic_objective=next_plan)
                except (TypeError, ValueError, KeyError):
                    memory_rejections += 1
            result["memory_update_rejections"] = memory_rejections
            staged._last_measurement_source_timestamp_s = measurements.get(
                "score_observed_at_s", policy._last_measurement_source_timestamp_s)

            # Commit is intentionally a short set of non-failing attribute swaps.
            policy.explorer = staged.explorer
            policy.behaviour = staged.behaviour
            policy._gameplay_plan = staged._gameplay_plan
            policy._objective_indicators = next_indicators
            policy._episode_memory = staged._episode_memory
            policy._confirmed_lesson_provenance = staged._confirmed_lesson_provenance
            policy._last_score = staged._last_score
            policy._last_measurements = staged._last_measurements
            policy._processed_measurement_ids = staged._processed_measurement_ids
            policy._processed_measurement_id_set = staged._processed_measurement_id_set
            policy._last_measurement_source_timestamp_s = staged._last_measurement_source_timestamp_s
            self.last_applied_request_id = source["request_id"]
            if semantic_grounding_result is not None:
                policy._emit_debug_event("gca_v4.semantic_grounding", {
                    "state": "applied", **semantic_grounding_result})
                policy._emit_debug_event("gca_v4.semantic_grounding", {
                    "state": "completed", **semantic_grounding_result})
            policy._emit_debug_event("gca_v4.measurement", {
                **measurements, "source_observation_id": source["source_observation_id"],
                "source_timestamp_s": source["source_timestamp_s"],
                "target_feedback": target_feedback})
        except (Exception, asyncio.CancelledError) as error:
            incomplete = getattr(error, "finish_reason", None) is not None
            result.update(state="incomplete" if incomplete else (
                "invalid" if result["model_response_received"] else "failed"),
                raw_text=getattr(error, "raw_text", None),
                finish_reason=getattr(error, "finish_reason", None),
                error=f"{type(error).__name__}: {error}"[:350])
            if source is not None:
                policy._emit_debug_event("gca_v4.semantic_grounding", {
                    "state": "failed", "source_observation_id": source.get(
                        "source_observation_id"),
                    "candidate_count": len(source.get("visual_candidates", ())),
                    "error": result["error"]})
        policy._emit_debug_event("model.response", {
            **source, **result, "source_timestamp_s": float(observation.t)})
        policy._emit_debug_event("gca_v4.strategy", {
            **source, "state": result["state"], "guidance_count": result.get("guidance_count", 0),
            "named_action_count": result.get("named_action_count", 0),
            "error": result.get("error"), "source_timestamp_s": float(observation.t)})

    async def close(self, policy):
        task, source = self.inflight, self.source
        self.inflight = self.source = None
        self.source_frame = None
        if task is not None:
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
            policy._emit_debug_event("model.response", {
                **source, "state": "cancelled", "model_response_received": False})


# V8 response normalization lives here; no script catalogue or executor is involved.
import math
import re
from typing import Any, Mapping

MAX_GAMEPLAY_PLAN_WORDS = 50
_NON_SCORE_INDICATOR_NAME = re.compile(
    r"\b(?:hp|health|lives?|energy|mana|shield|armou?r|ammo|fuel)\b", re.I)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def retain_gameplay_plan(current: str, proposed: str) -> str:
    current = current if isinstance(current, str) else ""
    if not isinstance(proposed, str) or not proposed.strip():
        return current
    if len(proposed) > 700 or len(proposed.split()) > MAX_GAMEPLAY_PLAN_WORDS:
        raise ValueError("gameplay_plan must be a string of at most 50 words")
    return proposed.strip()


def validate_objective_indicators(value: Any) -> list[dict[str, Any]]:
    if not isinstance(value, list) or len(value) > 24:
        raise ValueError("objective indicators must be an array of at most 24 regions")
    normalized = {}
    for index, region in enumerate(value):
        if (not isinstance(region, Mapping) or
                not {"name", "kind", "bbox_normalized"}.issubset(region) or
                set(region) - {"name", "kind", "bbox_normalized", "reward_semantics"}):
            raise ValueError(f"objective indicator {index} has an invalid shape")
        name = region["name"].strip() if isinstance(region["name"], str) else ""
        kind, box = region["kind"], region["bbox_normalized"]
        if (not name or len(name) > 80 or kind not in {"score", "resource"} or
                not isinstance(box, (list, tuple)) or len(box) != 4 or
                any(not _is_number(item) or not 0 <= float(item) <= 1 for item in box)):
            raise ValueError(f"objective indicator {index} has an invalid name, kind, or bbox")
        x0, y0, x1, y1 = map(float, box)
        if x1 <= x0 or y1 <= y0:
            raise ValueError(f"objective indicator {index} has a zero-area bbox")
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
        normalized[name.casefold()] = {"name": name, "kind": kind,
            "bbox_normalized": [x0, y0, x1, y1], "reward_semantics": normalized_semantics}
    return list(normalized.values())


def merge_objective_indicators(existing: Any, discovered: Any) -> list[dict[str, Any]]:
    prior, fresh = validate_objective_indicators(existing), validate_objective_indicators(discovered)
    merged = {row["name"].casefold(): row for row in (*prior, *fresh)}
    fresh_names = {row["name"].casefold() for row in fresh}
    rows = sorted(merged.values(), key=lambda row: (
        {"score": 0, "resource": 1}.get(row["kind"], 2),
        row["name"].casefold() not in fresh_names))
    return rows[:24]
