"""VLM player: one model turn produces one action through the shared executor."""

# Modified by GCA: persist the profile name instead of a machine-local profile path.
# Original Game2Player code remains under Apache-2.0; see THIRD_PARTY_NOTICES.md.

from __future__ import annotations

import asyncio
import json
import time
from collections import deque
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from agents import create_client, create_client_config
from catalog.models import load_model
from catalog.models._base import thinking_level
from agents.types import ContextEntry
from harnesses.actions import NOTES_MAX_WORDS, REPORT_ACTION, ActionPlan
from harnesses.base import Decision, HarnessContext, HarnessObservation

from .memory import DEFAULT_HISTORY_IMAGES, DEFAULT_HISTORY_STEPS, VLMHistory
from .prompting import ACTION_CONTRACT, build_prompt


@dataclass(frozen=True, slots=True)
class VLMConfig:
    """Model request options and the lengths of its chronological history."""

    history_steps: int = DEFAULT_HISTORY_STEPS
    images_max: int = DEFAULT_HISTORY_IMAGES
    # A thinking level the model profile offers; anything but "off" also switches the
    # prompt to its thinking form.
    thinking: str | None = None
    # Request fields set by the run (temperature, top_p, max_tokens, ...). The value
    # "episode" stands for the episode's random seed.
    sampling: Mapping[str, Any] = field(default_factory=dict)
    # Offer REPORT_ACTION, with which the agent ends an episode whose game is broken.
    report_tool: bool = False
    # Every `review_every` steps the model also rewrites its notes; 0 turns it off.
    review_every: int = 0
    prompt_suffix: str = ""
    system_prompt_override: str | None = None
    minimal_context: bool = False
    # Per-request effort overrides preserve the episode-wide setting for other
    # strategic tasks while allowing a latency-sensitive first objective call.
    request_thinking_overrides: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.thinking is not None:
            object.__setattr__(self, "thinking", thinking_level(self.thinking))
        overrides = {str(key): thinking_level(value)
                     for key, value in dict(self.request_thinking_overrides or {}).items()}
        object.__setattr__(self, "request_thinking_overrides", overrides)
        object.__setattr__(self, "sampling", dict(self.sampling or {}))
        if self.images_max < 0:
            raise ValueError("images_max must be non-negative")
        if self.history_steps < 0:
            raise ValueError("history_steps must be non-negative")
        if self.review_every < 0:
            raise ValueError("review_every must be non-negative")


class VLMHarness:
    """Screenshot-based player with one configurable chronological history."""

    agent_id = "vlm"
    observation_mode = "screenshot"
    step_interval_s = 0.05
    page_init_scripts: tuple[str, ...] = ()

    def __init__(
        self,
        *,
        model_id: str,
        config: VLMConfig | None = None,
    ):
        self.model_id = model_id
        self.profile = load_model(model_id)
        requested = config or VLMConfig()
        self.config = replace(requested, thinking=self.profile.resolve_thinking(requested.thinking))
        self.action_contract = replace(
            ACTION_CONTRACT,
            report=self.config.report_tool,
            notes=self.config.review_every > 0,
        )
        self._memory = VLMHistory(
            history_steps=self.config.history_steps, images_max=self.config.images_max,
        )
        self._client = None
        self._screenshots: deque[Path] = deque()
        self._steps = 0
        self._harness_seed: int | None = None
        self._game_id: str | None = None
        self._notes: tuple[int, str] | None = None  # (step it was written at, text)
        # Optional recorder installed only for an explicit dataset capture run.
        # It is called after prompt/context assembly and before model inference.
        self.request_capture: Callable[[dict[str, Any]], None] | None = None
        self.capture_request_id: str | None = None
        self.capture_request_type: str | None = None
        self.actor_metadata = {
            "kind": "vlm",
            "agent": self.agent_id,
            "model_id": self.profile.model_name,
            "model": self.profile.model,
            "backend": self.profile.backend,
            "codec": self.profile.codec,
            "model_profile": self.profile.to_mapping(),
            "config": {
                "thinking": self.config.thinking,
                "request_thinking_overrides": dict(self.config.request_thinking_overrides),
                "sampling": dict(self.config.sampling),
                "report_tool": self.config.report_tool,
                "images_max": self.config.images_max,
                "history_steps": self.config.history_steps,
                "review_every": self.config.review_every,
            },
            "action_contract": {
                "max_actions": self.action_contract.max_actions,
                "duration_policy": self.action_contract.duration_policy,
                "report": self.action_contract.report,
                "note": self.action_contract.note,
                "notes": self.action_contract.notes,
            },
        }

    async def reset(self, context: HarnessContext, *, preserve_history: bool = False) -> None:
        if not preserve_history:
            self._clear_state()
        self._client = create_client(
            create_client_config(
                self._request_profile(context.seed),
                system_prompt=(self.config.system_prompt_override or build_prompt(
                    context=context,
                    profile=self.profile,
                    contract=self.action_contract,
                    memory_enabled=self.config.history_steps > 0,
                    thinking=self.config.thinking != "off",
                )),
                action_contract=self.action_contract,
            )
        )
        self._harness_seed = context.seed
        self._game_id = context.game_id
        if self.config.prompt_suffix:
            self._client.config.system_prompt = (
                (self._client.config.system_prompt or "") + "\n\n" + self.config.prompt_suffix
            )

    def request_reasoning_effort(self, request_type: str | None) -> str | None:
        return self.config.request_thinking_overrides.get(request_type or "", self.config.thinking)

    def _request_profile(self, seed: int | None, *, thinking: str | None = None):
        """The profile with the run's sampling and thinking level in its request fields."""
        sampling = {}
        for name, value in self.config.sampling.items():
            if value == "episode":
                if seed is None:
                    raise ValueError(f"sampling.{name} asks for the episode seed, which this run lacks")
                value = seed
            sampling[name] = value
        selected_thinking = self.config.thinking if thinking is None else thinking
        try:
            thinking_options = self.profile.thinking_request(selected_thinking)
        except ValueError:
            # The generated GPT-6 Luna medium profile describes the episode
            # default, while the same Codex model also supports low effort for
            # explicitly scoped requests. Keep this exception narrow so a
            # per-request override cannot silently invent options for other
            # providers or models.
            if (self.profile.backend != "codex_cli" or
                    self.profile.model != "gpt-6-luna" or selected_thinking != "low"):
                raise
            thinking_options = {"effort": "low"}
        options = _merged(self.profile.request_options, sampling, thinking_options)
        return replace(self.profile, request_options=options)

    async def step(self, observation: HarnessObservation) -> Decision:
        if self._client is None:
            raise RuntimeError("vlm.reset() must be called before step().")
        screenshot = observation.screenshot_path
        if screenshot is None:
            raise RuntimeError("vlm requires a screenshot observation.")
        request_profile = None
        if self.capture_request_type in self.config.request_thinking_overrides:
            request_profile = self._request_profile(
                self._harness_seed if hasattr(self, "_harness_seed") else None,
                thinking=self.request_reasoning_effort(self.capture_request_type))

        if self.config.minimal_context:
            context_entries = [entry for entry in observation.memory_context
                if getattr(entry, "type", None) != "image" or
                (getattr(entry, "image_path", None) and Path(entry.image_path).is_file())]
            request_deadline = None
            try:
                await self._capture_prepared_request(observation, screenshot, context_entries,
                    request_profile=request_profile)
                memory_image = None
                if (getattr(self.profile, "backend", None) == "http_chat" and
                        observation.visual_frame is not None):
                    memory_image = observation.visual_frame.compressed_rgb
                if memory_image is None:
                    request_options = ({"request_profile": request_profile}
                        if request_profile is not None else {})
                    actions = await asyncio.to_thread(self._client.get_actions,
                        screenshot, context_entries, request_deadline, **request_options)
                else:
                    request_options = ({"request_profile": request_profile}
                        if request_profile is not None else {})
                    actions = await asyncio.to_thread(self._client.get_actions,
                        screenshot, context_entries, request_deadline,
                        screenshot_bytes=memory_image, **request_options)
                trace = self._client.pop_logged_interaction() or {}
                structured = trace.get("structured_response")
                return Decision(
                    thinking=trace.get("thinking") if isinstance(trace.get("thinking"), str) else None,
                    model_output=str(trace.get("response_text") or ""),
                    structured_response=dict(structured) if isinstance(structured, Mapping) else None,
                    finish_reason=trace.get("finish_reason"),
                    usage=trace.get("usage") if isinstance(trace.get("usage"), Mapping) else None,
                    model_request=trace.get("raw_message_sent"), model_raw_response=trace.get("raw_response"),
                    provider_metadata={"transport_attempts": trace.get("transport_attempts"),
                                       "request_attempts": trace.get("request_attempts")},
                    model_screenshot_references=trace.get("screenshot_references"),
                )
            finally:
                self._steps += 1
            
        result = getattr(observation, "previous_result", None) or {}
        feedback = "\n".join(
            "Action was not executed: " + json.dumps(error.get("action"), ensure_ascii=False)
            + ". Reason: " + str(error["reason"]).replace("_", " ") + "."
            for error in result.get("errors", [])
        )
        if feedback:
            self._memory.record_feedback(feedback)
        context_entries = self._memory.entries()
        context_entries.extend(observation.memory_context)
        public_timing = []
        if observation.t is not None:
            public_timing.append(f"Elapsed game time: {max(0.0, observation.t):.2f} seconds.")
        if observation.remaining_s is not None:
            public_timing.append(f"Game time remaining: {max(0.0, observation.remaining_s):.1f} seconds.")
        if observation.frame_number is not None:
            public_timing.append(f"Current game frame: {observation.frame_number}.")
        if observation.public_info:
            for key in ("fps", "grid_frames", "watchdog_frames", "max_keys", "max_steps", "width", "height"):
                if key in observation.public_info:
                    public_timing.append(f"{key}: {observation.public_info[key]}.")
        if public_timing:
            context_entries.append(ContextEntry(
                type="text", role="user", field="timing",
                text=" ".join(public_timing)))
        if observation.public_info and observation.public_info.get("cpu_action_candidates"):
            context_entries.append(ContextEntry(
                type="text", role="user", field="cpu_action_candidates",
                text=("VALID CPU ACTION CANDIDATE IDS (use these exact IDs for guidance; "
                      "do not describe actions in place of IDs): " + json.dumps(
                          observation.public_info["cpu_action_candidates"],
                          ensure_ascii=False, separators=(",", ":")))))
        if observation.public_info and observation.public_info.get("runtime_constraints"):
            context_entries.append(ContextEntry(
                type="text", role="user", field="runtime_constraints",
                text="Current execution constraints: " + json.dumps(
                    observation.public_info["runtime_constraints"],
                    ensure_ascii=False, separators=(",", ":"))))
        if observation.held_state is not None:
            context_entries.append(ContextEntry(
                type="text", role="user", field="held_state",
                text="Inputs currently held: " + json.dumps(observation.held_state, ensure_ascii=False) + "."))
        if observation.program_left_s is not None:
            context_entries.append(ContextEntry(
                type="text", role="user", field="program_left",
                text=f"Current action program has {max(0.0, observation.program_left_s):.2f} seconds left."))
        if observation.last_action is not None:
            context_entries.append(ContextEntry(
                type="text", role="user", field="last_action",
                text="Previous action result: " + json.dumps(observation.last_action, ensure_ascii=False) + "."))
        if observation.action_outcome is not None:
            outcome = observation.action_outcome
            context_entries.append(ContextEntry(
                type="text", role="user", field="action_outcome",
                text="Previous input execution: " + json.dumps({
                    "actions": outcome.actions,
                    "completed": outcome.completed,
                    "errors": outcome.errors,
                    "program_status": outcome.program_status,
                    "program_reason": outcome.program_reason,
                    "input_events": outcome.input_events,
                }, ensure_ascii=False) + "."))
        if observation.game_knowledge is not None and observation.game_knowledge.facts:
            context_entries.append(ContextEntry(
                type="text", role="user", field="game_knowledge",
                text="Current agent-observed game knowledge: " + json.dumps([
                    {
                        "key": fact.key,
                        "value": fact.value,
                        "confidence": fact.confidence,
                        "source_observation_id": fact.source_observation_id,
                    }
                    for fact in observation.game_knowledge.facts
                ], ensure_ascii=False) + "."))
        legacy_frame_paths = {path for _timestamp, path in observation.frame_history}
        for frame in observation.recent_observations:
            if frame.screenshot_path != screenshot and frame.screenshot_path not in legacy_frame_paths:
                context_entries.append(ContextEntry(
                    type="text", role="user", field="frame_time",
                    text=f"Recent game frame at {frame.t:.2f} seconds."))
                context_entries.append(ContextEntry(
                    type="image", role="user", image_path=frame.screenshot_path,
                    field="recent_observation"))
        for timestamp, image_path in observation.frame_history:
            if image_path != screenshot:
                context_entries.append(ContextEntry(
                    type="text", role="user", field="frame_time",
                    text=f"Recent game frame at {timestamp:.2f} seconds."))
                context_entries.append(ContextEntry(
                    type="image", role="user", image_path=image_path, field="frame_history"))
        if feedback and not any(entry.field == "feedback" and entry.text == feedback
                                for entry in context_entries):
            context_entries.append(ContextEntry(type="text", role="user", text=feedback, field="feedback"))
        # Historical images are optional. A bounded frame store may have evicted
        # an unleased frame since it entered this context; omit it rather than
        # failing or handing a stale temporary path to the provider.
        context_entries = [entry for entry in context_entries
            if entry.type != "image" or (entry.image_path and Path(entry.image_path).is_file())]
        review = self._review_due()
        # After the cached history, so neither moves the request prefix.
        if self._notes is not None:
            written_at, notes = self._notes
            context_entries.append(ContextEntry(
                type="text", role="user", field="notes", text=f"(written at step {written_at}) {notes}"))
        if review:
            context_entries.append(ContextEntry(
                type="text", role="user", field="review",
                text=f"step {self._steps + 1} is a review step: also rewrite your notes in `notes`."))
        try:
            await self._capture_prepared_request(observation, screenshot, context_entries,
                request_profile=request_profile)
            request_deadline = (observation.public_info or {}).get(
                "inference_deadline_monotonic_s")
            memory_image = None
            if (getattr(self.profile, "backend", None) == "http_chat" and
                    observation.visual_frame is not None):
                memory_image = observation.visual_frame.compressed_rgb
            if memory_image is None:
                request_options = ({"request_profile": request_profile}
                    if request_profile is not None else {})
                actions = await asyncio.to_thread(self._client.get_actions,
                    screenshot, context_entries, request_deadline, **request_options)
            else:
                request_options = ({"request_profile": request_profile}
                    if request_profile is not None else {})
                actions = await asyncio.to_thread(self._client.get_actions,
                    screenshot, context_entries, request_deadline,
                    screenshot_bytes=memory_image, **request_options)
            trace = self._client.pop_logged_interaction() or {}
            thinking = trace.get("thinking")
            thinking = thinking if isinstance(thinking, str) else None
            finish_reason = trace.get("finish_reason")
            usage = trace.get("usage") if isinstance(trace.get("usage"), Mapping) else None
            arguments = trace.get("tool_arguments") if isinstance(trace.get("tool_arguments"), Mapping) else {}
            if review:
                self._keep_notes(arguments.get("notes"))
            if actions and actions[0].get("action") == REPORT_ACTION:
                return Decision(
                    thinking=thinking,
                    note=arguments.get("note"),
                    model_output=str(trace.get("response_text") or ""),
                    finish_reason=finish_reason,
                    report=str(actions[0].get("reason") or "").strip() or "(no reason given)",
                    usage=usage,
                    model_request=trace.get("raw_message_sent"),
                    model_raw_response=trace.get("raw_response"),
                    provider_metadata={"transport_attempts": trace.get("transport_attempts"),
                                       "request_attempts": trace.get("request_attempts")},
                    model_screenshot_references=trace.get("screenshot_references"),
                )
            note = arguments.get("note")
            structured = None
            if self.action_contract.structured_schema is not None:
                raw_structured = trace.get("structured_response")
                structured = dict(raw_structured) if isinstance(raw_structured, Mapping) else None
            self._memory.record(
                screenshot=screenshot,
                actions=[] if structured is not None else actions,
                note=note.strip() if isinstance(note, str) and note.strip() else None,
            )
            return Decision(
                plan=ActionPlan(actions),
                thinking=thinking,
                note=arguments.get("note"),
                model_output=str(trace.get("response_text") or ""),
                structured_response=structured,
                finish_reason=finish_reason,
                usage=usage,
                model_request=trace.get("raw_message_sent"),
                model_raw_response=trace.get("raw_response"),
                provider_metadata={"transport_attempts": trace.get("transport_attempts"),
                                   "request_attempts": trace.get("request_attempts")},
                model_screenshot_references=trace.get("screenshot_references"),
            )
        finally:
            self._steps += 1
            self._screenshots.append(screenshot)
            self._trim_screenshots()

    async def _capture_prepared_request(
        self,
        observation: HarnessObservation,
        screenshot: Path,
        context_entries: list[ContextEntry],
        *,
        request_profile: Any | None = None,
    ) -> None:
        """Journal the exact assembled system/user text and image references pre-call."""
        if self.request_capture is None:
            return
        profile = request_profile or self._request_profile(
            self._harness_seed if hasattr(self, "_harness_seed") else None,
            thinking=self.request_reasoning_effort(self.capture_request_type))
        contract = self._client.config.action_contract if self._client is not None else self.action_contract
        record = {
            "request_id": self.capture_request_id or observation.observation_id or
                          f"{observation.episode_id or 'episode'}:{observation.step_index}",
            "request_type": self.capture_request_type,
            "game_id": self._game_id,
            "episode_id": observation.episode_id,
            "observation_id": observation.observation_id,
            "elapsed_s": observation.t,
            "created_at_monotonic_s": time.monotonic(),
            "screenshot_path": str(observation.screenshot_archive_path or screenshot),
            "system_prompt": self._client.config.system_prompt if self._client is not None else "",
            "context_entries": [
                {"type": item.type, "role": item.role, "field": item.field,
                 "text": item.text, "image_path": str(item.image_path) if item.image_path else None}
                for item in context_entries
            ],
            "model_configuration": {
                "model": profile.model,
                "model_name": profile.model_name,
                "backend": profile.backend,
                "reasoning_effort": profile.request_options.get("reasoning_effort", self.config.thinking),
                "request_options": dict(profile.request_options),
                "context_capacity": getattr(profile, "context_capacity", None),
            },
            "response_contract": {
                "name": contract.structured_name,
                "schema": contract.structured_schema,
                "instructions": contract.instructions(),
                "max_actions": contract.max_actions,
                "duration_policy": contract.duration_policy,
            },
        }
        await asyncio.to_thread(self.request_capture, record)

    def _review_due(self) -> bool:
        every = self.config.review_every
        return every > 0 and self._steps > 0 and self._steps % every == 0

    def _keep_notes(self, notes: object) -> None:
        """Replace the notes with the ones written on this review step; a review that
        wrote none keeps the old ones."""
        if not isinstance(notes, str) or not notes.strip():
            return
        words = notes.split()
        if len(words) > NOTES_MAX_WORDS:
            notes = " ".join(words[:NOTES_MAX_WORDS]) + " ..."
        self._notes = (self._steps + 1, notes.strip())

    async def close(self) -> None:
        self._client = None
        self._clear_state()

    def _trim_screenshots(self) -> None:
        keep = min(self.config.images_max, self.config.history_steps)
        while len(self._screenshots) > keep:
            # The path belongs to the capture/frame store. It may still be
            # referenced by an asynchronous strategic request or controller.
            self._screenshots.popleft()

    def _clear_state(self) -> None:
        self._memory.clear()
        self._steps = 0
        self._notes = None
        while self._screenshots:
            self._screenshots.popleft()


def _merged(*parts: Mapping[str, Any]) -> dict[str, Any]:
    """Later request fields win; nested mappings (e.g. chat_template_kwargs) merge."""
    out: dict[str, Any] = {}
    for part in parts:
        for key, value in part.items():
            if isinstance(value, Mapping) and isinstance(out.get(key), Mapping):
                out[key] = _merged(out[key], value)
            else:
                out[key] = dict(value) if isinstance(value, Mapping) else value
    return out


__all__ = ["VLMHarness", "VLMConfig"]
