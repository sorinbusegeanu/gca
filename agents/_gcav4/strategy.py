"""Single-flight V8 requests and observation-bound response application."""
import asyncio
from collections import deque
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from uuid import uuid4

from . import prompt_v8


class Strategy:
    def __init__(self, *, max_images=10):
        self.inflight = None
        self.source = None
        self.next_at = 0.0
        self.max_images = max(1, int(max_images))
        self.frames = deque(maxlen=self.max_images)
        self.last_frame_at = float("-inf")
        self.last_applied_request_id = None

    async def _request(self, client, prompt, frames, *, max_words):
        with TemporaryDirectory(prefix="gca-v8-") as directory:
            paths = []
            for index, frame in enumerate(frames):
                path = Path(directory) / f"{index}.jpg"
                path.write_bytes(frame)
                paths.append(path)
            return await client.run_structured(prompt=prompt, image_paths=paths,
                schema=prompt_v8.response_schema(max_words),
                system_prompt=prompt_v8.SYSTEM.format(max_words=max_words))

    def submit(self, policy, observation, *, active):
        if not active or policy.client is None:
            return
        frame = observation.image_bytes
        if frame is None and observation.screenshot_path:
            frame = observation.screenshot_path.read_bytes()
        if not frame:
            return
        now = float(observation.t)
        if now - self.last_frame_at >= policy._strategic_screenshot_frequency_s:
            self.frames.append((observation.observation_id, frame))
            self.last_frame_at = now
        if self.inflight is not None or now < self.next_at:
            return
        if now < policy._strategic_initial_wait_s:
            return
        game = policy._context.game
        notes = getattr(getattr(getattr(game, "player", None), "context", None), "control_notes", "")
        keys, buttons = policy.strategy_controls()
        guidance = policy.behaviour.strategy or {}
        gameplay_feedback = {
            "behaviour_outcomes": list(policy.behaviour.evidence)[-6:],
            "current_matches": {kind: len(objects) for kind, _, objects in policy.behaviour.visible},
            "player_located": policy.behaviour.player is not None,
            "player_location_source": policy.behaviour.localization_source,
            "player_position_normalized": [round(value / size, 3) for value, size in
                zip(policy.behaviour.player.point, policy.behaviour.viewport)] if policy.behaviour.player else None,
            "measurements": policy._last_measurements,
        }
        current_measurements = policy._last_measurements or {}
        compact = lambda value: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        current_controls = {
            "bindings": guidance.get("controls"),
            "allowed_keys": sorted(keys),
            "mouse_buttons": sorted(buttons),
        }
        memory = {
            "retained_findings": guidance.get("strategic_findings", ""),
            "persistent_guidance": guidance.get("guidance", []),
        }
        game_name = (getattr(game, "game_name", None) or getattr(game, "name", None) or
                     getattr(game, "game_id", None) or "unknown")
        prompt = prompt_v8.USER.format(
            game_name=game_name,
            game_rules=f"{getattr(game, 'game_rules', '') or getattr(game, 'description', '')}",
            controls=f"{compact(current_controls)}\nPublic control notes: {notes or ''}",
            player=compact(guidance.get("player")),
            gameplay_plan=policy._gameplay_plan or "(no plan yet)",
            guidance=compact(guidance.get("guidance", [])),
            shoot=compact({"enabled": bool(guidance.get("shoot", False)),
                "binding": (guidance.get("controls") or {}).get("shoot")
                    if isinstance(guidance.get("controls"), dict) else None}),
            objective_indicators=compact(policy._objective_indicators),
            score=compact(current_measurements.get("score")),
            indicator_values=compact(current_measurements.get("indicator_values", [])),
            gameplay_feedback=compact(gameplay_feedback),
            memory=compact(memory))
        recent = [(identifier, data) for identifier, data in self.frames
                  if identifier != observation.observation_id]
        recent.append((observation.observation_id, frame))
        recent = recent[-self.max_images:]
        source = {"request_id": uuid4().hex, "request_type": "strategic_v8",
                  "prompt_variant": "v8", "source_observation_id": observation.observation_id,
                  "source_timestamp_s": now, "started_at": time.monotonic(),
              "feedback_count": len(gameplay_feedback["behaviour_outcomes"]),
                  "image_index": [{"observation_id": identifier} for identifier, _ in recent],
                  "score_generation": policy._score_context_generation}
        self.source = source
        self.next_at = now + policy._strategic_interval_s
        policy._emit_debug_event("model.request.created", {
            **source, "state": "started", "request_sent": True})
        self.inflight = asyncio.create_task(self._request(policy.client, prompt,
            tuple(data for _, data in recent), max_words=policy._strategic_max_words),
            name="gca-v8-strategy")

    def harvest(self, policy, observation):
        task = self.inflight
        if task is None or not task.done():
            return
        source = self.source
        self.inflight = self.source = None
        result = {"state": "failed", "model_response_received": False}
        try:
            reply, latency = task.result()
            result.update(model_response_received=True, latency_s=latency, usage=reply.get("usage"))
            if source["request_id"] == self.last_applied_request_id:
                raise ValueError("duplicate V8 measurement response")
            if source["score_generation"] != policy._score_context_generation:
                raise ValueError("obsolete gameplay context")
            accepted = prompt_v8.validate(reply["parsed"], *policy.strategy_controls(),
                max_words=policy._strategic_max_words)
            next_plan = retain_gameplay_plan(policy._gameplay_plan, accepted["gameplay_plan"])
            next_indicators = merge_objective_indicators(
                policy._objective_indicators, accepted["objective_indicators"])
            policy.explorer.install_control_bindings(
                accepted["controls"], *policy.strategy_controls())
            policy.behaviour.install(accepted)
            policy._gameplay_plan = next_plan
            policy._objective_indicators = next_indicators
            result.update(state="completed", guidance_count=len(accepted["guidance"]), **accepted)
            previous_measurement_time = policy._last_measurement_source_timestamp_s
            source_timestamp_s = float(source["source_timestamp_s"])
            source["measurement_interval_s"] = ([float(previous_measurement_time), source_timestamp_s]
                if previous_measurement_time is not None else None)
            measurements = policy._apply_strategic_measurements(accepted, source, observation)
            # Measurement application consumes the staged indicator semantics;
            # retain the full merged catalogue after it records the values.
            policy._objective_indicators = next_indicators
            policy._last_measurement_source_timestamp_s = source_timestamp_s
            self.last_applied_request_id = source["request_id"]
            policy._emit_debug_event("gca_v4.measurement", {
                **measurements, "source_observation_id": source["source_observation_id"],
                "source_timestamp_s": source["source_timestamp_s"]})
        except (Exception, asyncio.CancelledError) as error:
            result.update(state="invalid" if result["model_response_received"] else "failed",
                          error=f"{type(error).__name__}: {error}"[:350])
        policy._emit_debug_event("model.response", {
            **source, **result, "source_timestamp_s": float(observation.t)})
        policy._emit_debug_event("gca_v4.strategy", {
            **source, "state": result["state"], "guidance_count": result.get("guidance_count", 0),
            "error": result.get("error"), "source_timestamp_s": float(observation.t)})

    async def close(self, policy):
        task, source = self.inflight, self.source
        self.inflight = self.source = None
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
