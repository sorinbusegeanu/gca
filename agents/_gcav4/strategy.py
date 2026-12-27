"""Single-flight V8 requests and observation-bound response application."""
import asyncio
from collections import deque
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from uuid import uuid4

from . import prompt_v8
from .strategic_scripts import merge_objective_indicators, retain_gameplay_plan


class Strategy:
    def __init__(self):
        self.inflight = None
        self.source = None
        self.next_at = 0.0
        self.frames = deque(maxlen=3)
        self.last_frame_at = float("-inf")
        self.last_measurements = None

    async def _request(self, client, prompt, frames):
        with TemporaryDirectory(prefix="gca-v8-") as directory:
            paths = []
            for index, frame in enumerate(frames):
                path = Path(directory) / f"{index}.jpg"
                path.write_bytes(frame)
                paths.append(path)
            return await client.run_structured(prompt=prompt, image_paths=paths,
                                               schema=prompt_v8.SCHEMA, system_prompt=prompt_v8.SYSTEM)

    def submit(self, policy, observation, *, active):
        if not active or policy.client is None:
            return
        frame = observation.image_bytes
        if frame is None and observation.screenshot_path:
            frame = observation.screenshot_path.read_bytes()
        if not frame:
            return
        now = float(observation.t)
        if now - self.last_frame_at >= .4:
            self.frames.append((observation.observation_id, frame))
            self.last_frame_at = now
        if self.inflight is not None or now < self.next_at:
            return
        game = policy._context.game
        notes = getattr(getattr(getattr(game, "player", None), "context", None), "control_notes", "")
        keys, buttons = policy.strategy_controls()
        guidance = policy.behaviour.strategy or {}
        feedback = {
            "player": guidance.get("player"), "controls": guidance.get("controls"),
            "guidance": guidance.get("guidance"), "shoot": guidance.get("shoot"),
            "plan": policy._gameplay_plan, "findings": guidance.get("strategic_findings"),
            "visible_measurements": self.last_measurements,
            "behaviour_outcomes": list(policy.behaviour.evidence)[-6:],
            "current_matches": {kind: len(objects) for kind, _, objects in policy.behaviour.visible},
            "player_located": policy.behaviour.player is not None,
        }
        prompt = prompt_v8.USER.format(
            rules=f"{getattr(game, 'game_rules', '') or getattr(game, 'description', '')}\n{notes or ''}",
            keys=", ".join(sorted(keys)), buttons=", ".join(sorted(buttons)),
            feedback=json.dumps(feedback, ensure_ascii=False, separators=(",", ":")))
        recent = [(identifier, data) for identifier, data in self.frames
                  if identifier != observation.observation_id][-2:]
        recent.append((observation.observation_id, frame))
        source = {"request_id": uuid4().hex, "request_type": "strategic_v8",
                  "prompt_variant": "v8", "source_observation_id": observation.observation_id,
                  "source_timestamp_s": now, "started_at": time.monotonic(),
                  "feedback_count": len(feedback["behaviour_outcomes"]),
                  "image_index": [{"observation_id": identifier} for identifier, _ in recent],
                  "score_generation": policy._score_context_generation}
        self.source = source
        self.next_at = now + policy._strategic_interval_s
        policy._emit_debug_event("model.request.created", {
            **source, "state": "started", "request_sent": True})
        self.inflight = asyncio.create_task(self._request(policy.client, prompt,
            tuple(data for _, data in recent)), name="gca-v8-strategy")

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
            if source["score_generation"] != policy._score_context_generation:
                raise ValueError("obsolete gameplay context")
            accepted = prompt_v8.validate(reply["parsed"], *policy.strategy_controls())
            measurements = {key: accepted[key] for key in
                            ("score", "indicator_values", "gameplay_failures")}
            next_plan = retain_gameplay_plan(policy._gameplay_plan, accepted["gameplay_plan"])
            next_indicators = merge_objective_indicators(
                policy._objective_indicators, accepted["objective_indicators"])
            policy.behaviour.install(accepted)
            policy._gameplay_plan = next_plan
            policy._objective_indicators = next_indicators
            result.update(state="completed", guidance_count=len(accepted["guidance"]), **accepted)
            if self.last_measurements is not None:
                previous_score, score = self.last_measurements["score"], measurements["score"]
                if previous_score is not None and score is not None:
                    measurements["score_delta"] = score - previous_score
                previous_indicators = {row["name"]: row["value"]
                                       for row in self.last_measurements["indicator_values"]}
                measurements["indicator_changes"] = {
                    row["name"]: row["value"] - previous_indicators[row["name"]]
                    for row in measurements["indicator_values"]
                    if row["value"] is not None and previous_indicators.get(row["name"]) is not None}
            self.last_measurements = measurements
            policy._apply_strategic_measurements(accepted, {**source, "image_index": [{
                "observation_id": source["source_observation_id"],
                "timestamp_s": source["source_timestamp_s"]}]}, observation)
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
