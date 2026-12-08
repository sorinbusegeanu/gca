"""One computer-use client lifecycle independent of model provider."""

from __future__ import annotations

import base64
from io import BytesIO
from dataclasses import replace
import json
import logging
import re
import time
import threading
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from PIL import Image

from .backends import Backend
from .codecs import chat_tool_arguments, structured_response_arguments
from .types import (Action, ContextEntry, CUAClientConfig,
                    ModelRateLimitError, ModelRequestError, ModelTransientError,
                    ModelUsageLimitError, Observation)
from .context_management import (ContextManager, ContextOverflowError,
                                validate_structured_value)



def _no_action_hint(response: Any) -> str:
    """Say *why* a turn produced no action, using the provider's own response.

    Without this the warning is identical whether the model was truncated
    mid-JSON, returned prose, or deliberately emitted an empty action list --
    and the response itself is not persisted anywhere in the episode.
    """
    if not isinstance(response, Mapping):
        return ""
    choices = response.get("choices")
    choice = choices[0] if isinstance(choices, list) and choices else None
    if not isinstance(choice, Mapping):
        return ""
    message = choice.get("message")
    content = ""
    if isinstance(message, Mapping):
        content = str(message.get("content") or "").strip()
    parts = [f"finish_reason={choice.get('finish_reason')!r}"]
    usage = response.get("usage")
    if isinstance(usage, Mapping):
        parts.append(f"completion_tokens={usage.get('completion_tokens')}")
    parts.append(
        f"content={content[:300]!r}" if content else "content=<empty>"
    )
    return " (" + ", ".join(parts) + ")"


class CUAClient:
    """Stateless model transport; agent versions own context and control logic."""

    def __init__(self, config: CUAClientConfig, backend: Backend):
        self.config = config
        self.backend = backend
        self._logger = logging.getLogger(f"CUAClient.{config.profile.model_name}")
        self._last_interaction: dict[str, Any] | None = None
        self._request_lock = threading.Lock()

    @staticmethod
    def _observation(path: Path) -> Observation:
        raw = path.read_bytes()
        with Image.open(path) as image:
            width, height = image.size
            mime = Image.MIME[image.format]
        encoded = base64.b64encode(raw).decode("ascii")
        return Observation(
            screenshot_path=path,
            width=width,
            height=height,
            data_url=f"data:{mime};base64,{encoded}",
            image_base64=encoded,
        )

    @staticmethod
    def _observation_bytes(path: Path, raw: bytes) -> Observation:
        with Image.open(BytesIO(raw)) as image:
            width, height = image.size
            mime = Image.MIME.get(image.format, "image/jpeg")
        encoded = base64.b64encode(raw).decode("ascii")
        return Observation(path, width, height, f"data:{mime};base64,{encoded}", encoded)

    @staticmethod
    def _context_estimate_payload(observation: Observation,
                                  entries: list[ContextEntry], system_prompt: str | None,
                                  contract: Any, *, max_tokens: int) -> dict[str, Any]:
        content: list[dict[str, Any]] = []
        for entry in entries:
            if entry.type == "text" and entry.text:
                content.append({"type": "text", "text": entry.text})
            elif entry.type == "image":
                content.append({"type": "image_url", "image_url": {"url": "historical"}})
        content.append({"type": "text", "text": "Current game screen:"})
        content.append({"type": "image_url", "image_url": {"url": observation.data_url}})
        payload: dict[str, Any] = {"messages": [], "max_tokens": max_tokens}
        if system_prompt:
            payload["messages"].append({"role": "system", "content": system_prompt})
        payload["messages"].append({"role": "user", "content": content})
        if contract.structured_schema is not None:
            payload["response_format"] = {"type": "json_schema", "json_schema": {
                "name": contract.structured_name or "gameplay_response",
                "schema": dict(contract.structured_schema)}}
        return payload

    @classmethod
    def _plain(cls, value: Any, seen: set[int] | None = None) -> Any:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        if isinstance(value, Path):
            return str(value)
        if isinstance(value, (bytes, bytearray)):
            return "<binary>"
        active = seen if seen is not None else set()
        marker = id(value)
        if marker in active:
            return "<circular>"
        active.add(marker)
        try:
            if isinstance(value, dict):
                return {str(key): cls._plain(item, active) for key, item in value.items()}
            if isinstance(value, (list, tuple, set)):
                return [cls._plain(item, active) for item in value]
            for method_name in ("model_dump", "to_dict"):
                method = getattr(value, method_name, None)
                if callable(method):
                    try:
                        return cls._plain(method(), active)
                    except Exception as exc:
                        logging.getLogger(__name__).warning(
                            "Could not serialize %s using %s; trying the next representation: %s: %s",
                            type(value).__name__, method_name, type(exc).__name__, exc,
                            exc_info=True)
                        pass
            raw_dict = getattr(value, "__dict__", None)
            if isinstance(raw_dict, dict):
                return cls._plain(raw_dict, active)
            return str(value)
        finally:
            active.discard(marker)

    @classmethod
    def _redact_images(cls, value: Any) -> Any:
        if isinstance(value, dict):
            return {str(key): cls._redact_images(item) for key, item in value.items()}
        if isinstance(value, list):
            return [cls._redact_images(item) for item in value]
        if isinstance(value, str):
            if value.lower().startswith("data:image/") and ";base64," in value.lower():
                return "<image>"
            if len(value) > 512 and re.fullmatch(r"[A-Za-z0-9+/=_-]+", value):
                return "<binary>"
        return value

    @classmethod
    def _stringify_request(cls, value: Any) -> str:
        return json.dumps(
            cls._redact_images(cls._plain(value)),
            ensure_ascii=False,
            indent=2,
            default=str,
        )

    @classmethod
    def _stringify_response(cls, value: Any) -> str:
        plain = cls._plain(value)
        if isinstance(plain, (dict, list)):
            return json.dumps(plain, ensure_ascii=False, default=str)
        return str(plain)

    def _set_trace(
        self,
        *,
        screenshot: Path,
        request: Any,
        response: Any,
        actions: list[Action],
        thinking: str | None,
        error: str | None,
        context_entries: list[ContextEntry],
        finish_reason: str | None = None,
        structured_response: dict[str, Any] | None = None,
    ) -> None:
        response_text = ""
        usage = response.get("usage") if isinstance(response, Mapping) else None
        if isinstance(response, Mapping):
            choices = response.get("choices")
            choice = choices[0] if isinstance(choices, list) and choices else None
            message = choice.get("message") if isinstance(choice, Mapping) else None
            if isinstance(message, Mapping):
                response_text = str(message.get("content") or "")
                if message.get("tool_calls"):
                    calls = json.dumps(message["tool_calls"], ensure_ascii=False, default=str)
                    response_text = f"{response_text}\n{calls}" if response_text else calls
        arguments = chat_tool_arguments(response)
        if arguments is not None and "note" not in arguments and isinstance(arguments.get("reasoning"), str):
            arguments["note"] = arguments["reasoning"]
        self._last_interaction = {
            "screenshot_path": screenshot,
            "prompt": self.config.system_prompt,
            "system_prompt": self.config.system_prompt,
            "user_prompt": "Current game screen:",
            "raw_message_sent": self._stringify_request(request),
            "raw_response": self._stringify_response(response),
            "response_text": response_text,
            "parsed_action": actions[0] if len(actions) == 1 else None,
            "parsed_actions": list(actions),
            "error": error,
            "context_entries": list(context_entries),
            "screenshot_references": ([
                {"path": str(entry.image_path), "role": entry.field or "historical"}
                for entry in context_entries if entry.type == "image" and entry.image_path
            ] + [{"path": str(screenshot), "role": "current"}]),
            "model_name": self.config.model,
            "thinking": thinking,
            "note": arguments.get("note") if arguments else None,
            "finish_reason": finish_reason,
            # The computer_use call's own arguments (its short note, review
            # `notes`), which parsing strips from the action.
            "tool_arguments": arguments,
            "structured_response": structured_response,
            "usage": self._plain(usage) if isinstance(usage, Mapping) else None,
            "transport_attempts": (self._plain(response.get("_gca_transport_attempts"))
                if isinstance(response, Mapping) else None),
            "context_management": (self._plain(request.get("_gca_context"))
                if isinstance(request, Mapping) else None),
            "request_attempts": None,
        }

    def get_actions(
        self,
        screenshot_path: Path,
        context_entries: list[ContextEntry] | None = None,
        deadline_monotonic_s: float | None = None,
        screenshot_bytes: bytes | None = None,
        request_profile: Any | None = None,
    ) -> list[Action]:
        # VLMHarness runs this blocking method in a worker thread. Cancelling the
        # coroutine cannot stop that thread, so serialize access to the per-episode
        # interaction trace until the provider call finishes or its transport timeout.
        with self._request_lock:
            return self._get_actions_locked(screenshot_path, context_entries,
                                            deadline_monotonic_s, screenshot_bytes,
                                            request_profile)

    def _get_actions_locked(
        self,
        screenshot_path: Path,
        context_entries: list[ContextEntry] | None = None,
        deadline_monotonic_s: float | None = None,
        screenshot_bytes: bytes | None = None,
        request_profile_override: Any | None = None,
    ) -> list[Action]:
        observation = (self._observation_bytes(screenshot_path, screenshot_bytes)
                       if screenshot_bytes is not None else self._observation(screenshot_path))
        context = list(context_entries or [])
        attempt_events: list[dict[str, Any]] = []
        profile = request_profile_override or self.config.profile
        context_manager = ContextManager(model=profile.model,
            context_capacity=getattr(profile, "context_capacity", None),
            backend_capacity=getattr(profile, "backend_context_capacity", None),
            provider_capacity=getattr(profile, "provider_context_capacity", None),
            tokenizer=getattr(profile, "tokenizer", None),
            image_processor=getattr(profile, "image_processor", None),
            image_token_estimator=getattr(profile, "image_token_estimator", None))
        recovered = False
        recovery_max_tokens: int | None = None
        transient_failures = 0
        for attempt in range(1, 5):
            attempt_started = time.monotonic()
            request_profile = profile
            if recovery_max_tokens is not None:
                try:
                    request_profile = replace(request_profile, max_tokens=recovery_max_tokens)
                except TypeError:
                    pass
            if deadline_monotonic_s is not None:
                remaining = deadline_monotonic_s - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("model request episode deadline elapsed before retry")
                try:
                    options = dict(getattr(request_profile, "request_options", {}) or {})
                    if deadline_monotonic_s is not None:
                        options["_gca_deadline_monotonic_s"] = deadline_monotonic_s
                    request_profile = replace(request_profile,
                        request_timeout=min(float(request_profile.request_timeout), remaining),
                        request_options=options)
                except TypeError:
                    pass
            try:
                turn = self.backend.run(
                    request_profile,
                    observation,
                    self.config.system_prompt,
                    context,
                    self.config.action_contract,
                )
                attempt_events.append({"attempt": attempt, "state": "completed",
                    "latency_s": max(0.0, time.monotonic() - attempt_started),
                    "context": ((turn.request or {}).get("_gca_context")
                        if isinstance(turn.request, Mapping) else None),
                    "provider_attempts": ((turn.response or {}).get("_gca_transport_attempts")
                        if isinstance(turn.response, Mapping) else None)})
                if turn.finish_reason in {"length", "max_tokens", "max_output_tokens"} and not recovered:
                    before_count = len(context)
                    context = ContextManager.compact_context_entries(context, stage=4)
                    probe_payload = self._context_estimate_payload(observation, context,
                        self.config.system_prompt, self.config.action_contract,
                        max_tokens=profile.max_tokens)
                    estimate = context_manager.estimate(probe_payload)
                    available = max(0, estimate.context_capacity -
                                    estimate.total_input_tokens)
                    desired = max(profile.max_tokens + 128, profile.max_tokens * 2)
                    recovery_max_tokens = min(available, desired)
                    if recovery_max_tokens > profile.max_tokens:
                        recovered = True
                        attempt_events[-1].update({"state": "truncated_recovery_scheduled",
                            "context": estimate.as_dict(), "recovery_max_tokens": recovery_max_tokens,
                            "compactions": [{"stage": "truncation_recovery",
                                "context_entries_before": before_count,
                                "context_entries_after": len(context),
                                "context_tokens_after": estimate.total_input_tokens + recovery_max_tokens}]})
                        continue
                    attempt_events[-1].update({"state": "truncated_no_recovery_capacity",
                        "context": estimate.as_dict()})
                break
            except Exception as exc:
                attempt_events.append({"attempt": attempt, "state": "failed",
                    "latency_s": max(0.0, time.monotonic() - attempt_started),
                    "error": f"{type(exc).__name__}: {exc}"})
                logging.getLogger(__name__).warning(
                    "Model request attempt %s/3 failed: %s", attempt, exc)
                if isinstance(exc, ContextOverflowError):
                    if not recovered and exc.recoverable:
                        recovered = True
                        before_count = len(context)
                        context = ContextManager.compact_context_entries(context, stage=4)
                        after_estimate = context_manager.estimate(self._context_estimate_payload(
                            observation, context, self.config.system_prompt,
                            self.config.action_contract, max_tokens=profile.max_tokens))
                        attempt_events[-1].update({"state": "overflow_recovery_scheduled",
                            "provider_reported": exc.provider_reported,
                            "context": exc.estimate.as_dict(),
                            "compactions": [{"stage": "overflow_recovery",
                                "context_entries_before": before_count,
                                "context_entries_after": len(context),
                                "context_tokens_before": exc.estimate.total_tokens,
                                "context_tokens_after": after_estimate.total_tokens}]})
                        continue
                # Retry transport faults and rate limits only. Permanent request,
                # context and usage failures need changed input or external reset.
                retryable = isinstance(exc, (ModelTransientError, ModelRateLimitError))
                if retryable and transient_failures < 2:
                    transient_failures += 1
                    delay = exc.retry_after if isinstance(exc, ModelRateLimitError) else 5 * attempt
                    if deadline_monotonic_s is not None:
                        delay = min(delay, max(0.0, deadline_monotonic_s - time.monotonic()))
                        if delay <= 0:
                            raise TimeoutError("model request deadline elapsed during retry delay") from exc
                    time.sleep(delay)
                    continue
                self._set_trace(
                    screenshot=screenshot_path,
                    request=None,
                    response=None,
                    actions=[],
                    thinking=None,
                    error=str(exc),
                    context_entries=context,
                )
                if self._last_interaction is not None:
                    self._last_interaction["request_attempts"] = attempt_events
                    self._last_interaction["context_management_attempts"] = [
                        row for row in attempt_events if row.get("context") is not None]
                failure = ModelRequestError(
                    f"Model request failed after {attempt} attempt{"s" if attempt > 1 else ""}: {exc}")
                failure.context_management = ({**exc.estimate.as_dict(),
                    "compactions": [step for row in attempt_events
                        for step in row.get("compactions", [])],
                    "recovery_attempts": attempt_events, "recovery_outcome": "failed"}
                    if isinstance(exc, ContextOverflowError) else
                    getattr(exc, "context_management", None))
                raise failure from exc

        error = turn.error
        actions: list[Action] = []
        structured_response = None
        if self.config.action_contract.structured_schema is not None and not error:
            structured_response = structured_response_arguments(
                turn.response, self.config.action_contract.structured_name or "gameplay_response"
            )
            if structured_response is not None:
                schema_error = validate_structured_value(
                    structured_response, dict(self.config.action_contract.structured_schema))
                if schema_error:
                    structured_response = None
                    error = f"Structured model response failed schema validation: {schema_error}"
            if structured_response is not None:
                # The structured object is not an action; this sentinel keeps the
                # existing one-plan lifecycle alive while the harness consumes the
                # dedicated response field from the interaction trace.
                actions = [{"action": "wait"}]
        if not error and not actions and not turn.actions:
            error = "Expected at least one action, received none" + _no_action_hint(
                turn.response
            )
        elif not error and not actions:
            try:
                actions = self.config.action_contract.normalize(turn.actions).actions
            except ValueError as exc:
                error = str(exc)

        self._set_trace(
            screenshot=screenshot_path,
            request=turn.request,
            response=turn.response,
            actions=actions,
            thinking=turn.thinking,
            error=error,
            context_entries=context,
            finish_reason=turn.finish_reason,
            structured_response=structured_response,
        )
        if self._last_interaction is not None:
            self._last_interaction["request_attempts"] = attempt_events
            self._last_interaction["context_management_attempts"] = [
                row for row in attempt_events
                if row.get("context") is not None or row.get("compactions")]
            context_management = self._last_interaction.get("context_management")
            if isinstance(context_management, dict):
                context_management["recovery_attempts"] = self._last_interaction[
                    "context_management_attempts"]
                context_management["recovery_outcome"] = "recovered" if recovered else "none"
        if error:
            self._logger.warning("%s", error)
        return actions

    def pop_logged_interaction(self) -> dict[str, Any] | None:
        interaction = self._last_interaction
        self._last_interaction = None
        return interaction


__all__ = ["CUAClient"]
