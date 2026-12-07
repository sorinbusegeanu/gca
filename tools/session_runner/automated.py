"""One automated session loop shared by every agent harness."""

# Modified by GCA: VLM contexts omit evaluator data and record decision latency.
# Original Game2Player code remains under Apache-2.0; see THIRD_PARTY_NOTICES.md.

from __future__ import annotations

import asyncio
import hashlib
import json
import logging
from collections.abc import Callable
from collections import deque
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from typing import Any, Literal

from playwright.async_api import Error as PlaywrightError

from env.action_executor import ActionExecutor
from env.game_state_tracker import build_policy_state_bundle_tracker
from harnesses.base import ActionOutcome, AgentHarness, HarnessContext, HarnessObservation, PublicTaskInstructions
from harnesses.policy.policies import is_terminal
from tools.trajectory_recorder.recorder import TrajectoryRecorder, RecordingConfig
from tools.trace import TraceWriter
from tools.trace.writer import redact_multimodal_request
from tools.trace.render import render_episode

LOGGER = logging.getLogger(__name__)


InferenceMode = Literal["realtime", "paused"]


def _archive_model_screenshot_references(
    source_refs: list[dict[str, Any]], archive: Callable[[Path], str],
) -> list[dict[str, Any]]:
    """Archive existing screenshot sources referenced by a model request."""
    result = []
    for ref in source_refs:
        path = Path(str(ref.get("path", "")))
        if path.is_file():
            result.append({**ref, "path": archive(path)})
    return result


class AutomatedTrajectoryRecorder(TrajectoryRecorder):
    """Drive the normal recorder with a pluggable harness."""

    def __init__(
        self,
        config: RecordingConfig,
        *,
        harness: AgentHarness,
        inference_mode: InferenceMode | None,
    ):
        self.harness = harness
        config.player_type = str(
            harness.actor_metadata.get("agent")
            or harness.actor_metadata.get("kind")
            or "automated"
        )
        config.actor_metadata = dict(harness.actor_metadata)
        super().__init__(config)
        self.inference_mode = self._resolve_inference_mode(inference_mode)
        self.config.actor_metadata = {
            **dict(self.harness.actor_metadata),
            "inference_mode": self.inference_mode,
        }
        self._executor: ActionExecutor | None = None
        self._active_action_started_s: float | None = None
        self._first_action_input_s: float | None = None
        self._policy_state_bundle_tracker = (
            build_policy_state_bundle_tracker()
            if self.harness.actor_metadata.get("kind") == "policy"
            else None
        )
        self._step_index = 0
        self._previous_result: dict[str, Any] | None = None
        self._last_observation_latency_s = 0.0
        # (screen digest, task progress) of the latest observations, newest last: the
        # evidence attached to a report that the game is broken.
        self._recent: deque[tuple[str | None, Any]] = deque(maxlen=50)
        self._trace_writer: TraceWriter | None = None

    def _prepare_output_dir(self) -> None:
        super()._prepare_output_dir()
        plan = self.config.run_plan or {}
        self._trace_writer = TraceWriter(
            self.episode_dir, run_id=str(plan.get("name", "session")),
            game_id=self.game_id, episode_id=self.episode_id,
        )
        self._trace_writer.emit("episode.started", {"actor": self.config.player_type,
            "seed": self.config.random_seed}, critical=True)

    async def run(self):
        try:
            return await super().run()
        finally:
            if self._trace_writer is not None:
                self._trace_writer.emit("episode.ended", {"outcome": self._outcome,
                    "stop_reason": self._stop_reason, "steps": self._step_index},
                    elapsed_s=self._elapsed_t(), critical=True)
                metrics = self._trace_writer.close()
                (self.episode_dir / "trace_metrics.json").write_text(
                    json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
                try:
                    render_episode(self.episode_dir)
                except Exception:
                    LOGGER.warning("Episode rendering failed for %s; trace metrics are preserved",
                                   self.episode_dir, exc_info=True)

    def _write_executed_input(self, event: dict[str, Any]) -> None:
        if (event.get("event") in {"keydown", "mousedown"} and
                self._active_action_started_s is not None and self._first_action_input_s is None):
            self._first_action_input_s = asyncio.get_running_loop().time()
        super()._write_executed_input(event)
        if self._trace_writer is not None:
            self._trace_writer.emit("input.dispatched", event, elapsed_s=self._elapsed_t(),
                                    critical=True)

    def _resolve_inference_mode(self, requested: InferenceMode | None) -> InferenceMode:
        if requested is not None:
            return requested
        if self.harness.actor_metadata.get("kind") == "vlm" and self.task is not None:
            return "paused" if self.task.pause_during_inference else "realtime"
        return "realtime"

    def _context(self) -> HarnessContext:
        game = self.game
        task = self.task
        if self.harness.actor_metadata.get("kind") == "vlm":
            # Keep runtime paths, readiness details, evaluator configuration and task
            # scoring out of the player-facing context. The recorder retains full data.
            game = replace(
                self.game,
                game_roles=[
                    replace(role, controls=role.controls.copy(), context=replace(role.context))
                    for role in self.game.game_roles
                ],
                url=None,
                readiness_timeout_s=None,
            )
            task = PublicTaskInstructions(task_prompt=self.task.task_prompt) if self.task else None
        return HarnessContext(
            game_id=self.game_id,
            game=game,
            task=task,
            action_contract=self.harness.action_contract,
            seed=self.config.random_seed,
        )

    def _build_episode_id(self) -> str:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        actor = str(self.config.player_type or "automated")
        if self.harness.actor_metadata.get("kind") == "vlm":
            model = str((self.config.actor_metadata or {}).get("model_id") or "model")
            actor = f"{actor}_{model}"
        label = self.task_id or "freeplay"
        return f"{self.game_id}_{label}_{actor}_{stamp}".replace("/", "-")

    def _report_evidence(self, reason: str, t: float) -> dict[str, Any]:
        """The report with what the recording itself says: for how many of the latest
        observations the screen and the task progress have not changed."""
        def unchanged(index: int) -> int:
            values = [entry[index] for entry in self._recent]
            if not values or values[-1] is None:
                return 0
            count = 0
            for value in reversed(values[:-1]):
                if value != values[-1]:
                    break
                count += 1
            return count

        return {
            "reason": reason,
            "step": self._step_index,
            "t": round(t, 6),
            "screen_unchanged_steps": unchanged(0),
            "progress_unchanged_steps": unchanged(1),
            "progress": self._recent[-1][1] if self._recent else None,
        }

    async def _capture_state(self, page) -> dict[str, Any] | None:
        state = await self.tracker.capture(page)
        return state if isinstance(state, dict) else None

    async def _observe(
        self, page
    ) -> tuple[HarnessObservation, dict[str, Any] | None]:
        trusted_state, policy_state = await self._capture_state_bundle(page)
        screenshot = None
        if self.harness.observation_mode == "screenshot":
            if self.manager is None:
                raise RuntimeError("Browser manager is unavailable.")
            screenshot_capture_started = asyncio.get_running_loop().time()
            screenshot = await self.manager.capture_screenshot(
                f"agent_step_{self._step_index:06d}.png"
            )
            screenshot_capture_completed = asyncio.get_running_loop().time()
        else:
            screenshot_capture_started = screenshot_capture_completed = None
        self._recent.append((
            hashlib.sha256(screenshot.read_bytes()).hexdigest() if screenshot else None,
            self._eval_metrics.get("progress_current", self._eval_metrics.get("progress")),
        ))
        screenshot_ref = (self._trace_writer.archive_screenshot(screenshot)
                          if screenshot is not None and self._trace_writer is not None else None)
        if self._trace_writer is not None:
            self._trace_writer.emit("observation.available", {
                "step": self._step_index, "screenshot": screenshot_ref,
                "capture_started_monotonic_s": screenshot_capture_started,
                "capture_completed_monotonic_s": screenshot_capture_completed,
            }, elapsed_s=self._elapsed_t(), correlations={"observation_id":
                f"{self.config.episode_id or 'episode'}:{self._step_index}"})
        return (
            HarnessObservation(
                step_index=self._step_index,
                t=self._elapsed_t(),
                policy_state=policy_state,
                screenshot_path=screenshot,
                previous_result=self._previous_result,
                episode_id=self.config.episode_id,
                observation_id=f"{self.config.episode_id or 'episode'}:{self._step_index}",
                captured_at_monotonic_s=asyncio.get_running_loop().time(),
                action_outcome=ActionOutcome.from_result(self._previous_result),
            ),
            trusted_state,
        )

    async def _capture_state_bundle(
        self, page
    ) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
        if self._policy_state_bundle_tracker is None:
            return (await self._capture_state(page), None)
        bundle = await self._policy_state_bundle_tracker.capture(page)
        if not isinstance(bundle, dict):
            return None, None
        state = bundle.get("state")
        policy_state = bundle.get("policy_state")
        return (
            state if isinstance(state, dict) else None,
            policy_state if isinstance(policy_state, dict) else None,
        )

    def _page_init_scripts(self) -> tuple[str, ...]:
        if self.harness.actor_metadata.get("kind") != "policy":
            return ()
        return tuple(self.harness.page_init_scripts)

    async def _observe_and_decide(self, page):
        # Freeze before image readback so the scene stays at the decision boundary.
        pause_for_inference = self.inference_mode == "paused"
        pause_before_image = (
            pause_for_inference and self.config.smooth_video
            and self.harness.observation_mode == "screenshot"
        )
        paused = pause_before_image and await self._begin_inference_pause()
        try:
            observation_started = asyncio.get_running_loop().time()
            try:
                observation, state = await self._observe(page)
            except PlaywrightError as exc:
                self._last_observation_latency_s = max(
                    0.0, asyncio.get_running_loop().time() - observation_started
                )
                observation_error = exc
            else:
                self._last_observation_latency_s = max(
                    0.0, asyncio.get_running_loop().time() - observation_started
                )
                if is_terminal(state):
                    return observation, state, None
                if pause_for_inference and not pause_before_image:
                    paused = await self._begin_inference_pause()
                inference_started = asyncio.get_running_loop().time()
                trace_model = self.harness.actor_metadata.get("kind") == "vlm"
                request_id = observation.observation_id
                if trace_model and self._trace_writer is not None:
                    self._trace_writer.emit("model.request.created", {
                        "model_id": self.config.actor_metadata.get("model_id"),
                    }, elapsed_s=observation.t,
                        correlations={"request_id": request_id,
                                      "observation_id": observation.observation_id}, critical=True)
                try:
                    decision = await self.harness.step(observation)
                except asyncio.CancelledError:
                    if trace_model and self._trace_writer is not None:
                        self._trace_writer.emit("model.response", {
                            "state": "cancelled", "error": "inference task cancelled",
                        }, elapsed_s=observation.t,
                            correlations={"request_id": request_id,
                                          "observation_id": observation.observation_id}, critical=True)
                    raise
                except Exception as exc:
                    if trace_model and self._trace_writer is not None:
                        client = getattr(self.harness, "_client", None)
                        interaction = client.pop_logged_interaction() if client is not None else None
                        if isinstance(interaction, dict) and interaction.get("raw_message_sent"):
                            payload, image_parts = redact_multimodal_request(
                                interaction["raw_message_sent"])
                            refs = [{"path": self._trace_writer.archive_screenshot(
                                Path(str(ref["path"]))), "role": ref.get("role")}
                                for ref in interaction.get("screenshot_references", [])
                                if isinstance(ref, dict) and ref.get("path") and
                                Path(str(ref["path"])).is_file()]
                            self._append_trace_jsonl("model_requests.jsonl", {
                                "request_id": request_id, "observation_id": observation.observation_id,
                                "request_payload": payload, "image_parts": image_parts,
                                "screenshot_references": refs,
                                "request_attempts": interaction.get("request_attempts"),
                            })
                        self._trace_writer.emit("model.response", {
                            "state": "failed", "error": f"{type(exc).__name__}: {exc}",
                            "request_attempts": (interaction.get("request_attempts")
                                if isinstance(interaction, dict) else None),
                        }, elapsed_s=observation.t,
                            correlations={"request_id": request_id,
                                          "observation_id": observation.observation_id}, critical=True)
                    raise
                decision.inference_latency_s = max(
                    0.0, asyncio.get_running_loop().time() - inference_started
                )
                return observation, state, decision
        finally:
            if paused:
                await self._end_inference_pause()

        # A reloaded page must be running while its readiness hook initializes.
        if not await self._recover_navigation(observation_error):
            raise observation_error
        return None

    async def _after_task_reset(self) -> None:
        if self._executor is not None:
            await self._executor.release_all_inputs()
        self._previous_result = None
        await self.harness.reset(self._context())

    def _max_steps(self) -> int | None:
        if self.config.max_steps is not None:
            return self.config.max_steps
        if (
            self.task is not None
            and self.harness.actor_metadata.get("kind") == "vlm"
        ):
            return self.task.max_steps
        return None

    async def _wait_for_stop(self) -> None:
        page = self.manager.page if self.manager else None
        if page is None:
            raise RuntimeError("Browser page is unavailable.")

        self._executor = ActionExecutor(page, self.game.player.controls,
                                        on_input=self._write_executed_input)
        try:
            await self.harness.reset(self._context())
            max_steps = self._max_steps()

            while self._stop_event and not self._stop_event.is_set():
                if self._gameplay_ready is not None:
                    await self._gameplay_ready.wait()
                if self._stop_deadline is not None:
                    if self._elapsed_t() >= self._stop_deadline:
                        self._request_stop(self._outcome, self._stop_reason or "terminal")
                        break
                    await asyncio.sleep(0.05)
                    continue
                if (
                    self.config.duration_s is not None
                    and self._elapsed_t() >= self.config.duration_s
                ):
                    await self._stop_at_limit("duration")
                    break
                if max_steps is not None and self._step_index >= max_steps:
                    await self._stop_at_limit("max_steps")
                    break
                if self._wall_clock_spent():
                    await self._stop_at_limit("wall_clock")
                    break
                turn_started = asyncio.get_running_loop().time()
                result = await self._observe_and_decide(page)
                if result is None:
                    continue
                observation, trusted_state, decision = result
                if self._trace_writer is not None:
                    action_payload = list(decision.plan.actions)
                    event = self._trace_writer.emit("agent.decision", {
                        "step": self._step_index, "actions": action_payload,
                        "thinking": decision.thinking, "note": decision.note,
                        "finish_reason": decision.finish_reason,
                        "usage": decision.usage, "inference_latency_s": decision.inference_latency_s,
                        "model_output": decision.model_output,
                        "provider_metadata": decision.provider_metadata,
                    }, elapsed_s=observation.t,
                        correlations={"observation_id": observation.observation_id}, critical=True)
                    if decision.model_request:
                        request_payload, image_parts = redact_multimodal_request(decision.model_request)
                        source_refs = decision.model_screenshot_references or ([{
                            "path": str(observation.screenshot_path), "role": "current"}]
                            if observation.screenshot_path else [])
                        screenshot_refs = _archive_model_screenshot_references(
                            source_refs, self._trace_writer.archive_screenshot)
                        request_id = observation.observation_id or f"step-{self._step_index}"
                        self._append_trace_jsonl("model_requests.jsonl", {
                            "request_id": request_id, "observation_id": observation.observation_id,
                            "created_at_monotonic_s": observation.captured_at_monotonic_s,
                            "request_payload": request_payload, "image_parts": image_parts,
                            "screenshot_references": screenshot_refs,
                            "model_id": self.config.actor_metadata.get("model_id"),
                        })
                        self._append_trace_jsonl("model_responses.jsonl", {
                            "request_id": request_id, "observation_id": observation.observation_id,
                            "response_arrived_monotonic_s": asyncio.get_running_loop().time(),
                            "raw_response": decision.model_raw_response or decision.model_output,
                            "parsed_actions": action_payload,
                            "thinking": decision.thinking, "finish_reason": decision.finish_reason,
                            "usage": decision.usage, "inference_latency_s": decision.inference_latency_s,
                            "provider_metadata": decision.provider_metadata,
                        })
                        self._trace_writer.emit("model.request", {
                            "request_id": request_id, "request_payload": request_payload,
                            "screenshot_references": screenshot_refs,
                        }, elapsed_s=observation.t,
                            correlations={"event_id": event["event_id"],
                                          "observation_id": observation.observation_id}, critical=True)
                        self._trace_writer.emit("model.response", {
                            "request_id": request_id,
                            "raw_response": decision.model_raw_response or decision.model_output,
                            "parsed_actions": action_payload, "finish_reason": decision.finish_reason,
                            "usage": decision.usage, "provider_metadata": decision.provider_metadata,
                        }, elapsed_s=observation.t,
                            correlations={"observation_id": observation.observation_id}, critical=True)
                # A finished game waits for the recorder to stop or reset the task.
                # Failed resets now raise an interface report instead of resuming play.
                if decision is None:
                    await self._executor.release_all_inputs()
                    if self.task is not None:
                        await asyncio.sleep(0.05)
                        continue
                    terminal = (
                        trusted_state.get("terminal") if trusted_state else None
                    )
                    outcome = "fail"
                    reason = "terminal"
                    if isinstance(terminal, dict):
                        outcome = str(terminal.get("outcome") or "fail")
                        reason = str(terminal.get("reason") or "terminal")
                    if self.config.stop_on_terminal and self._stop_deadline is None:
                        self._outcome = outcome if outcome in {"success", "fail"} else "terminal"
                        self._stop_reason = reason
                        self._stop_deadline = self._elapsed_t() + max(
                            0.0,
                            self.config.post_terminal_s,
                        )
                    await asyncio.sleep(0.05)
                    continue

                if self._gameplay_ready is not None:
                    await self._gameplay_ready.wait()
                if self._stop_event.is_set() or self._stop_deadline is not None:
                    continue
                if decision.stop:
                    self._request_stop("stopped", "agent_stop")
                    self._write_decision_timing(
                        step_index=self._step_index,
                        observation_latency_s=self._last_observation_latency_s,
                        inference_latency_s=decision.inference_latency_s,
                        action_latency_s=None,
                        observation_to_action_latency_s=asyncio.get_running_loop().time() - turn_started,
                    )
                    break

                inspections = [self._executor.inspect_action(action) for action in decision.plan.actions]
                # Persist every CUA response, including direct actions and parse
                # failures, so thinking incidence can be measured without feeding
                # the thinking back into the next observation.
                if self.harness.actor_metadata.get("kind") == "vlm" or decision.thinking:
                    self._write_actor_decision(
                        step_index=self._step_index,
                        actions=list(decision.plan.actions),
                        thinking=decision.thinking,
                        note=decision.note,
                        model_output=decision.model_output,
                        observation_t=observation.t,
                        valid=[bool(item["is_valid"]) for item in inspections],
                        finish_reason=decision.finish_reason,
                        report=decision.report,
                        usage=decision.usage,
                        inference_latency_s=decision.inference_latency_s,
                    )
                if decision.report is not None:
                    self._report = self._report_evidence(decision.report, observation.t)
                    self._request_stop("env_reported", "agent_report")
                    self._write_decision_timing(
                        step_index=self._step_index,
                        observation_latency_s=self._last_observation_latency_s,
                        inference_latency_s=decision.inference_latency_s,
                        action_latency_s=None,
                        observation_to_action_latency_s=asyncio.get_running_loop().time() - turn_started,
                    )
                    break
                action_started = asyncio.get_running_loop().time()
                self._active_action_started_s = action_started
                self._first_action_input_s = None
                try:
                    await self._executor.execute_actions(decision.plan.actions)
                finally:
                    self._active_action_started_s = None
                first_action_input = self._first_action_input_s
                action_latency = (first_action_input - action_started
                                  if first_action_input is not None else None)
                observation_to_action = (
                    first_action_input - turn_started if first_action_input is not None
                    else action_started - turn_started if decision.plan.actions
                    else None
                )
                self._write_decision_timing(
                    step_index=self._step_index,
                    observation_latency_s=self._last_observation_latency_s,
                    inference_latency_s=decision.inference_latency_s,
                    action_latency_s=action_latency,
                    observation_to_action_latency_s=observation_to_action,
                )
                if decision.counts_as_step:
                    self._step_index += 1
                    self._actor_steps = self._step_index
                self._previous_result = {
                    "actions": list(decision.plan.actions),
                    "errors": [
                        {"action": action, "reason": item["reason"]}
                        for action, item in zip(decision.plan.actions, inspections)
                        if not item["is_valid"]
                    ] if decision.plan.actions else [{"reason": "no_action_returned"}],
                }
                if self._trace_writer is not None:
                    self._trace_writer.emit("action.outcome", self._previous_result,
                        elapsed_s=observation.t, correlations={"observation_id": observation.observation_id})

                interval = max(0.0, float(self.harness.step_interval_s))
                if decision.plan.actions:
                    await asyncio.sleep(interval)
                elif interval > 0:
                    await asyncio.sleep(min(0.05, interval))
                else:
                    await asyncio.sleep(0)
        finally:
            if self._page_alive():
                await self._executor.release_all_inputs()
            await self.harness.close()

    def _append_trace_jsonl(self, name: str, record: dict[str, Any]) -> None:
        path = self.episode_dir / name
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")


__all__ = ["AutomatedTrajectoryRecorder", "InferenceMode"]
